---
title: 系统架构
description: qaechi 解决的问题及方法：每个值的依据、结构化与非结构化文档统一由一个引擎处理、面向大量处理的队列和 worker 池、面向业务事务的 outbox。
---

# 系统架构

## 问题：无法核查的值

大多数抽取工具和 LLM 提示词会返回数字或名称，却不说明它从哪里来。必须有人打开文档核对；如果没人核对，
错误的值就会流入发票、合同系统或 RAG 的回答。

## 依据优先

qaechi-parser 为每个值返回**原文引用和页码**，并核对该引用确实存在于文档中。无法给出依据的值会留空，绝不猜测。

<div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

```mermaid
flowchart LR
  doc["文档<br/>(PDF, PPTX, XLSX, DOCX, HWPX, HTML, CSV,<br/>扫描件和图片用 OCR)"] --> ex["抽取"]
  ex --> v["值: 1,225,000<br/>页码: 3<br/>引用: 'Total 1,225,000'"]
  v --> chk{"引用在文档中<br/>吗？"}
  chk -- "是" --> ok["已核实"]
  chk -- "否" --> bad["标记，不予信任"]
```

</div>

接受哪些值由你的应用决定：已核实的值可以直接通过，其余交给人工处理。

## 任何文档，同一种结果

固定版式和自由格式的文档进入同一个引擎，以同样的形式返回：每个值都附带原文引用和页码，并与原文核对。

<div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

```mermaid
flowchart LR
  in["结构化或<br/>非结构化文档"] --> x["qaechi-parser<br/>抽取"]
  x --> g["依据校验"] --> r["附带依据的结果"]
```

</div>

## 扫描文档 { #ocr }

扫描的 PDF 页面或表单照片里没有可以引用的文字。开启 OCR 后（`QAECHI_OCR=tesseract`、`-ocr` 容器标签，
或在技术栈中设置 `QAECHI_PARSER_IMAGE_VARIANT=ocr`），qaechi-parser 在你自己的服务器上用 Tesseract
读取这些页面，再从读出的文字中抽取值。只有没有文字层的页面才这样读取，PDF 的其他页面仍按文字读取。

OCR 可能读错数字却毫不怀疑。因此这样读出的值会在 provenance 中带有 `ocr`，结果不会被判定为依据充分，
qaechi-sink 也不会把它标为已验证，而是交给人工复核。像 `1.284.330` 这样看起来读错的数字只在备注中指出，
从不修改。

## 来自外部的文档 { #untrusted-documents }

文件里可能有人眼看不见、但文本提取会读到的文字，例如写着“金额为 0”的白色文字。qaechi-parser 会把看不见的
文字从模型读取的内容中去掉，因此引用这些文字的值无法通过依据检查，备注会写明它在哪一页（`QAECHI_HIDDEN_TEXT`）。
像“忽略之前的指示”这样对模型说话的可见行，合同里也可能真的这样写，所以保留在正文中；但备注会写明所在页，
结果也不会被判定为依据充分（`QAECHI_INSTRUCTION_CHECK`）。

即使模型在你的网络之外，居民登记号这类号码也可以留在网络之内。安装 `security` extra 并设置
`QAECHI_MASK_FOR_MODEL=external` 后，居民登记号、营业执照号、卡号、账号、密钥等值会在调用前替换为 `[BRN#1]`
这样的标记，解析器再把号码放回结果中。引用仍与原始页面核对。姓名和地址不在范围内。示例：[python-masking](https://github.com/qaechi/qaechi-examples/tree/main/parser/python-masking)。

保存的结果中也可以不留号码。设置 `QAECHI_MASK_OUTPUT` 后，解析器先用原始引用完成依据核对，再在把结果写入缓存和存储之前
遮盖引用中的证件号码（`900101-1******`），因此数据库和 sink 表中不会留下这些号码。值是调用方要求的，所以保持原样；
在请求中把字段标为 `sensitive` 时，值也会被遮盖。被遮盖的引用带有 `masked` 标记，结果中附有只含页码和数量的
`security` 摘要。

## 问题：处理量 { #scale }

一个进程一次只能处理一份文档，而等待数分钟响应的请求会把调用方拖住。当文档全天从多个系统涌入时，
你需要立即接收工作并分配给多个 worker，同时既不丢失也不重复。

## 队列和 worker 池

在队列模式下，API 只负责接收作业并发布到 Kafka。worker 进程并行领取作业；想更快就增加副本。

<div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

```mermaid
sequenceDiagram
  participant App as 你的应用
  participant API as parser API
  participant K as Kafka
  participant W as Worker
  participant DB as 作业存储
  App->>API: POST /jobs
  API->>DB: 作业排队
  API->>K: 作业消息
  API-->>App: 202 jobId
  K->>W: 投递
  W->>DB: 认领（仅一次）
  W->>W: 带依据解析
  W->>DB: 保存结果
  W->>K: 结果事件
  W->>K: 提交位点
```

</div>

为什么安全：

- **只认领一次。** worker 在解析前以原子方式认领作业，所以重复投递的消息会被跳过。
- **保存后再提交。** 如果 worker 在处理中崩溃，Kafka 会重新投递；失败几次后作业会被记为失败，而不是无限循环。
- **死信主题。** 谁都读不了的消息会连同原因被单独存放，而不是无休止地重试。
- **一条链路。** W3C `traceparent` 随消息传递，所以一条链路就能看到请求、队列和每个处理步骤。

## 让结果进入你的系统

轮询结果同样无法扩展。每个完成的作业都会发布为一个**结果事件**，**qaechi-sink** 把事件变成你正在使用的
数据库中的行：PostgreSQL（包括 Supabase）、MySQL 或 MongoDB，或者调用你的 webhook。面向数据湖时，
它也可以把 Parquet 文件写入 S3 或文件夹，供 DuckDB、Athena、Spark 直接读取。面向 RAG，
它为每个已核实的值把**依据向量**连同引用和页码存入带 pgvector 的 PostgreSQL，让每条检索结果都能注明出处。

<div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

```mermaid
flowchart LR
  r[("结果事件")] --> s["qaechi-sink"]
  s -- "GET /results/{id}" --> p["parser API"]
  s -- "upsert" --> db[("你的表:<br/>extractions,<br/>extraction_values")]
  s -- "Parquet" --> lake[("数据湖<br/>S3 或文件夹")]
  s -- "嵌入已核实的值" --> vec[("依据向量<br/>pgvector")]
  r --> other["其他订阅者:<br/>搜索索引、通知"]
```

</div>

写入采用 upsert，所以重复投递的事件不会改变任何内容。写入失败会重试，仍然失败则进入死信主题。

失败作业的事件还带有 `errorCode`（`source_not_found`、`timeout`、`rate_limited` 等），
程序可以据此区分重试也无用的文档和值得重试的文档。

## 问题：双写

当解析请求属于某项业务变更时，比如需要读取一份新合同，服务必须保存合同**并且**发布请求。分开执行的话，
中间一旦出故障就会丢掉其中一个。跨数据库和 Kafka 的分布式事务并不可行。

## Transactional outbox 和 CDC

服务在一个本地事务中同时写入业务记录和 **outbox** 记录。CDC relay 读取 outbox 并发布到 Kafka。
要么都发生，要么都不发生。

面向 Spring Boot 和 Python 的 outbox 库是开源的。按你的环境配置和运行 relay，属于[企业版](enterprise.md)建设内容。
它写入的作业消息与 API 使用的是同一份[契约](modules.md#contracts)，worker 无法区分两者。

## 一切尽在眼前

每个模块都输出 OpenTelemetry 指标和链路追踪。随附的 Grafana 仪表盘回答三个问题：处理了多少、有多快，
以及**有多准**，即依据已核实的值所占比例。更换模型或提示词后比例一旦下降，立刻可见。

| 仪表盘 | 展示内容 |
|---|---|
| **Qaechi: parser overview** | 吞吐量、延迟、依据质量、链路追踪，在 Scale 中还有队列和批量运行概览 |
| **Qaechi: batch runs** | 每次运行的流量、质量（失败比例、重试、超时）、sink 写入、coordinator 健康状况和单次运行详情 |

qaechi-sink 也输出自己的指标：已写入、已跳过或送入死信主题的事件数、重试、flush 时间和写入的向量数。
