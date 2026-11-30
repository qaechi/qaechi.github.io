---
title: 系统架构
description: qaechi 解决的问题及方法：每个值的依据、先走解析器再用 LLM、面向大量处理的队列和 worker 池、面向业务事务的 outbox。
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
  doc["文档<br/>(PDF, PPTX, XLSX, CSV)"] --> ex["抽取"]
  ex --> v["值: 1,225,000<br/>页码: 3<br/>引用: 'Total 1,225,000'"]
  v --> chk{"引用在文档中<br/>吗？"}
  chk -- "是" --> ok["已核实"]
  chk -- "否" --> bad["标记，不予信任"]
```

</div>

接受哪些值由你的应用决定：已核实的值可以直接通过，其余交给人工处理。

## 先走解析器，必要时才用 LLM

已知文档类型（账簿、对账单、你自己的格式）走**解析器路径**：精确、快速、不消耗 token。其他文档走
**LLM 路径**，同样必须引用依据。

<div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

```mermaid
flowchart LR
  in["文档和文档类型"] --> q{"有这种类型的<br/>解析器吗？"}
  q -- "有" --> p["解析器路径<br/>精确，零 token"]
  q -- "没有" --> l["LLM 路径<br/>给出引用和页码"]
  p --> r["附带依据的结果"]
  l --> g["引用核对和<br/>依据评级"] --> r
```

</div>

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
数据库中的行：PostgreSQL（包括 Supabase）、MySQL 或 MongoDB，或者调用你的 webhook。

<div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

```mermaid
flowchart LR
  r[("结果事件")] --> s["qaechi-sink"]
  s -- "GET /results/{id}" --> p["parser API"]
  s -- "upsert" --> db[("你的表:<br/>extractions,<br/>extraction_values")]
  r --> other["其他订阅者:<br/>搜索索引、通知"]
```

</div>

写入采用 upsert，所以重复投递的事件不会改变任何内容。写入失败会重试，仍然失败则进入死信主题。

## 问题：双写

当解析请求属于某项业务变更时，比如需要读取一份新合同，服务必须保存合同**并且**发布请求。分开执行的话，
中间一旦出故障就会丢掉其中一个。跨数据库和 Kafka 的分布式事务并不可行。

## Transactional outbox 和 CDC

服务在一个本地事务中同时写入业务记录和 **outbox** 记录。CDC relay 读取 outbox 并发布到 Kafka。
要么都发生，要么都不发生。

<div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

```mermaid
sequenceDiagram
  participant S as 你的服务
  participant DB as 你的数据库
  participant R as CDC relay
  participant K as Kafka
  S->>DB: BEGIN
  S->>DB: 保存合同
  S->>DB: 保存 outbox（解析请求）
  S->>DB: COMMIT
  R->>DB: 读取新的 outbox 记录
  R->>K: 发布作业消息
```

</div>

面向 Spring Boot 和 Python 的 outbox starter 属于[企业版](enterprise.md)阶段。它发布的作业消息与 API
使用的是同一份[契约](modules.md#contracts)，worker 无法区分两者。

## 一切尽在眼前

每个模块都输出 OpenTelemetry 指标和链路追踪。随附的 Grafana 仪表盘回答三个问题：处理了多少、有多快，
以及**有多准**，即依据已核实的值所占比例。更换模型或提示词后比例一旦下降，立刻可见。
