---
title: 模块组成
description: qaechi 的所有模块，是库还是服务器，在哪里运行，以及每项功能需要哪些模块。
---

# 模块组成

qaechi 由一组小模块组成。**库**作为依赖加入你的应用；**服务器**以容器或服务的形式运行在你的机器上。
只选择你的功能需要的部分。

<div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

```mermaid
flowchart TB
  subgraph app["在你的应用中（库）"]
    lib["qaechi-parser<br/>库"]
    con["qaechi-contracts<br/>消息模式"]
    sec["qaechi-security<br/>证件号码识别"]
    ev["qaechi-eval<br/>抽取结果评分"]
  end
  subgraph servers["在你的服务器上"]
    api["parser API"]
    w["parser worker"]
    sink["qaechi-sink"]
    bc["batch coordinator"]
  end
  subgraph infra["你运维或采购的基础设施"]
    k[("Kafka")]
    db[("PostgreSQL (pgvector),<br/>MySQL 或 MongoDB")]
    s3[("对象存储<br/>S3, SeaweedFS")]
    obs["VictoriaMetrics, Tempo,<br/>Grafana"]
  end
  con -. "相同的消息" .- api
  sec -. "隐藏号码" .- lib
  ev -. "评分" .- lib
  api --> k --> w
  w --> db
  k --> sink --> db
  bc -- "运行" --> k
  web["网页<br/>（内网、公告）"] -- "抓取" --> bc
  bc -- "保存的页面" --> s3
  s3 -. "源文档" .-> w
  sink -- "Parquet" --> s3
  api & w & sink & bc -. "指标、链路追踪" .-> obs
```

</div>

## 库与服务器 { #libraries-and-servers }

=== "库"

    | 模块 | 安装 | 提供 |
    |---|---|---|
    | **qaechi-parser** | `pip install "qaechi-parser[parse]"` | 在进程内解析：`parse_file(path, doc_type)` 返回附带引用和页码的值 |
    | <a id="contracts"></a>**qaechi-contracts** | `pip install qaechi-contracts`、Maven `io.github.qaechi:qaechi-contracts` | 消息和 API 模型（Python、Java record），以及任何语言都能使用的 [JSON Schema](../schemas/v1/job-message.schema.json)。模块之间兼容性的基准 |
    | qaechi-client | Maven `io.github.qaechi:qaechi-client`、Spring Boot starter | 面向 parser HTTP API 的 Java 客户端：提交作业、等待完成、读取结果 |
    | qaechi-outbox | `pip install qaechi-outbox`、Maven `io.github.qaechi:qaechi-outbox-spring-boot-starter` | 在一个事务中保存业务变更和解析请求 |
    | qaechi-batch（客户端） | `pip install qaechi-batch` | 在 Python、脚本或 Airflow 任务中启动并跟踪批处理运行：`BatchClient` 和 `qaechi-batch` CLI。安装 `[crawl]` 后，`qaechi-batch crawl` 保存网页及其附件并生成清单 |
    | qaechi-security | `pip install qaechi-security` | 在韩文和英文文本中查找居民登记号、卡号、密钥等。可在保存前遮盖，或在调用模型前替换为标记、再在回答中还原。无依赖，无网络调用。parser 的 `security` extra 使用它 |
    | qaechi-eval | `pip install "qaechi-eval[parse]"` | 把自己文档的抽取结果与标准答案对比评分，并列出更换模型或提示词后发生变化的字段。由模型逐个判定值的功能仍处于实验阶段，判定出错的比例用 `judge-check` 测量。每次执行一条命令后退出 |

    Java 模块（Java 17 及以上，[Maven Central](https://central.sonatype.com/namespace/io.github.qaechi)）版本统一：引入 BOM `io.github.qaechi:qaechi-bom` 即可保持一致。用法：[qaechi-java](https://github.com/qaechi/qaechi-java)。

=== "服务器"

    | 模块 | 命令 | 运行位置 | 扩展方式 |
    |---|---|---|---|
    | **parser API** | `qaechi-parser serve` | 靠近你的应用、位于网关之后的容器或服务 | 负载均衡器后的副本（使用数据库时无状态） |
    | **parser worker** | `qaechi-parser worker --processes N` | CPU 节点上的容器 | 每副本进程数 x 副本数，最多为主题分区数 |
    | **qaechi-sink** | `qaechi-sink run` | 靠近你的数据库的容器 | 副本（同一消费者组） |
    | **批处理协调器** | `qaechi-batch serve` | 靠近数据库和 Kafka 的容器 | 每个部署一个，多次运行共享 |

    预先连接好全部组件的技术栈：[qaechi-stack](https://github.com/qaechi/qaechi-stack)

## 安装选项（extras） { #extras }

=== "qaechi-parser"

    | Extra | 增加的内容 |
    |---|---|
    | *（无）* | 引擎：CSV 和文本、插件 |
    | `parse` | PDF、PPTX、XLSX、DOCX、HWPX(韩国 Hancom Office)、HTML 和 MHTML、HTTP 来源 |
    | `html` | 更好地识别网页正文（去掉导航和横幅） |
    | `llm` | LLM 抽取和评级：本地模型（Ollama）、任何 OpenAI 兼容端点、Claude 或 Azure OpenAI。评估可以使用另一个模型 |
    | `security` | 发送给模型之前把居民登记号等号码替换为标记，并在结果中还原（`QAECHI_MASK_FOR_MODEL`），在保存的引用中遮盖（`QAECHI_MASK_OUTPUT`），使用 qaechi-security |
    | `server` | HTTP API |
    | `otel` | OpenTelemetry 指标和链路追踪 |
    | `kafka` | 队列模式：worker 和 API 的发布 |
    | `postgres`、`mysql`、`mongodb` | 共享的作业和结果存储；只安装你在用的那一个 |
    | `redis` | 所有进程共享的结果缓存与 LLM 调用限额 |
    | `s3` | AWS S3 或 S3 兼容存储（SeaweedFS、Ceph、Cloudflare R2）中的来源 |
    | `ocr` | 用 Tesseract OCR 读取扫描 PDF 页面和图片文件（PNG、JPEG、TIFF）。需要 Tesseract 程序（`-ocr` 容器标签已包含） |

    - `qaechi-parser doctor` 不发送提示词，检查模型服务器、模型和上下文。修改模型设置后运行它。
    - 用于 retrieval 的嵌入通过 `QAECHI_EMBEDDING_PROVIDER`（`openai` 或 `ollama`）单独设置，因此聊天模型在本地时，嵌入也可以留在本地。

=== "qaechi-sink"

    | Extra | 增加的功能 |
    |---|---|
    | `kafka` | 从 Kafka 读取结果事件（运行 sink 所需） |
    | `postgres`、`mysql`、`mongodb` | 把值和证据写入对应数据库 |
    | `parquet` | 在文件夹或 S3 中写入 Parquet 文件，按日期和运行分区 |
    | `vectors` | 把证据向量写入带 pgvector 的 PostgreSQL，使用兼容 OpenAI 的嵌入 API |
    | `otel` | 指标：写入、跳过、发送到 dead-letter 主题的事件数，重试，flush 耗时，向量数 |

## 每项功能需要哪些模块

| 我想要 | 模块 | 基础设施 | 技术栈 |
|---|---|---|---|
| 在我的 Python 应用中解析文件 | qaechi-parser `[parse]` | 无 | Library |
| 用 LLM 带依据地抽取任何类型的文档 | qaechi-parser `[llm]` | 本地模型（Ollama，免费）或付费 API | 全部 |
| 从 Java、Node.js 等通过 HTTP 调用 | qaechi-parser `[server]` | 1 台服务器 | Lite |
| 查看处理量、延迟和依据质量 | `[otel]` 和仪表盘 | VictoriaMetrics、Tempo、Grafana | Lite 及以上 |
| 重启后保留作业和结果 | `[postgres]`、`[mysql]` 或 `[mongodb]` | 你的数据库 | Lite 及以上 |
| 用大量 worker 处理大批量 | `[kafka]` 加一个数据库 extra | Kafka、数据库 | Scale |
| 自动把结果送入我的数据库或应用 | qaechi-sink | Kafka、你的数据库、webhook 或对象存储（Parquet） | Scale、Batch |
| 从其他服务或语言发布作业 | qaechi-contracts（模式） | Kafka | Scale |
| 绝不丢失属于业务事务的请求 | outbox 和 CDC relay | Kafka、CDC | Enterprise |
| 一次性或每晚导入大量文档 | 批处理协调器 | Kafka、对象存储 | Batch |
| 从 Airflow 定时处理归档 | qaechi-batch 客户端 | Batch 技术栈 | Batch |
| 从网页（内网、Wiki、公开公告）抽取，并带回每个页面的链接 | qaechi-batch `[crawl]` | 对象存储 | Batch |
| 按语义搜索值，并给出引文和页码 | qaechi-sink `[vectors]` | 带 pgvector 的 PostgreSQL、嵌入 API | Scale、Batch |
| 让文档和模型留在我的网络内 | `[llm]` 加 Ollama 本地模型 | GPU、Mac 或 CPU | 全部（技术栈用 `ollama` profile）。阻断外部通信的封闭网络用 Enterprise |
| 读取扫描文档和图片，并把 OCR 读出的值交给人工复核 | qaechi-parser `[ocr]` 加 Tesseract | CPU，每页约 1 秒 | 全部（技术栈用 `QAECHI_PARSER_IMAGE_VARIANT=ocr`） |
| 去掉居民登记号等号码后把文档发给云端模型 | qaechi-parser `[llm,security]` | 无 | 全部（`QAECHI_MASK_FOR_MODEL=external`） |
| 不在保存的结果和 sink 表中留下证件号码 | qaechi-parser `[security]` | 无 | 全部（`QAECHI_MASK_OUTPUT`） |
| 在保存之前查找或遮盖我自己文本中的号码 | qaechi-security | 无 | Library |
| 用自己的文档测量准确率，并在更换模型前比较两次结果 | qaechi-eval `[parse]` | 无，或要测量的模型 | Library、Lite（`eval` profile）。Scale 和 Batch 使用相同的解析器和模型，在 Lite 上测量即可 |
