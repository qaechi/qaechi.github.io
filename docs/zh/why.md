---
title: 产品优势
description: AI 能读文档，却无法证明它读到了什么。qaechi 为每个值返回引用和页码，与原文核对，并运行在你自己的基础设施上。
---

# qaechi 产品优势

## AI 能读你的文档，却无法证明它读到了什么。

抽取演示起来容易，信任起来难。模型返回一个金额、一个日期或一个对方名称，仍然得有人打开 PDF 去核对；
如果没人核对，错误的数字就会进入发票、合同系统或 RAG 的回答。**对业务数据来说，"大概没错"是不够的。**

qaechi 反其道而行之：**没有依据，就没有值。**

## qaechi 的不同之处

<div class="grid cards" markdown>

-   **每个值都有依据**

    ---

    每个值都附带它所出自的原文引用和页码。审核人员只需核对一行，而不是整份文档。

-   **核对，而不是信任**

    ---

    qaechi 会核对每条引用是否真的存在于原文中。模型编造的引用会被标记，无法给出依据的值会留空，绝不猜测。

-   **为效率而设计**

    ---

    每份文档都用 qaechi 最高效的方式读取，成本低、结果稳定。每个值都必须引用依据。

-   **从笔记本到集群，同一套 API**

    ---

    Python 库、HTTP 服务、Kafka worker 池使用相同的请求和结果格式。扩展只是改配置，而不是重写。

-   **你自己的基础设施**

    ---

    你的数据库（PostgreSQL、Supabase、MySQL、MongoDB）、你的云或数据中心、你的模型，包括本地模型。Apache-2.0，不受厂商锁定。

-   **可度量的质量**

    ---

    仪表盘不仅显示处理了多少、有多快，还显示**有多准**：依据已核实的值所占的比例。更换模型或提示词后一旦下降，立刻可见。

</div>

## 由设计保证

<div class="qaechi-facts" markdown>

<div markdown>
**每个值**

要么附带引用和页码，要么为空
</div>

<div markdown>
**任何文档**

结构化或非结构化
</div>

<div markdown>
**1 套 API**

库、Lite、Scale 通用
</div>

<div markdown>
**4 种写入目标**

PostgreSQL、MySQL、MongoDB、webhook
</div>

<div markdown>
**Apache-2.0**

所有模块均开源
</div>

<div markdown>
**签名发布**

PyPI Trusted Publishing 和来源证明
</div>

</div>

## qaechi 与常见做法对比

| | **qaechi** | 直接给 LLM 写提示词 | OCR 加模板 | 云端文档 AI 服务 |
|---|---|---|---|---|
| 每个值的依据 | **引用和页码** | 无 | 字段位置 | 因服务而异 |
| 与原文核对依据 | **会** | 不会 | 不适用 | 少见 |
| 新版式无需新模板 | **可以** | 可以 | 不行：每种版式一个模板 | 常需训练 |
| 已知格式的成本 | **低**，按格式优化 | 每份文档都耗 token | 低 | 按页收费 |
| 在你的网络内运行 | **可以**，配合本地模型 | 仅限自托管模型 | 可以 | 不可以 |
| 结果写入你的数据库 | **内置**（sink） | 需自行开发 | 需自行开发 | 通过其 API |
| 准确率监控 | **内置**（依据仪表盘） | 需自行开发 | 少见 | 在其控制台中 |
| 锁定 | **无**，Apache-2.0 | 模型厂商 | 模板工具 | 高 |

这并不是说其他做法不好，而是说只有一种做法能让你有理由相信每一个值。

## 为生产环境而生

- **不丢失，不重复。** 作业以原子方式认领，结果保存后才提交位点，无法读取的消息连同原因一起进入死信主题。
- **结果直达你的系统已经在看的地方。** sink 把每个作业、值、页码和引用 upsert 到你的数据库，或调用带签名的 webhook。
- **安全的供应链。** 发布在 CI 中构建并签名；每个容器镜像都固定版本并经过扫描，存在可修复的高危或严重漏洞时构建失败。
- **默认私密。** 文档的临时副本在每个作业后删除，文档内容不会写入日志，API 也不打算暴露在互联网上。
- **端到端可观测。** 一条 OpenTelemetry 链路从 API 经过 Kafka，一直追踪到每个处理步骤。

## 契合你的技术栈

| | 可配合使用 |
|---|---|
| 语言 | Python 库；通过 HTTP 支持 Java、Node.js、TypeScript 等；所有消息都有 JSON Schema |
| 消息 | Apache Kafka、Amazon MSK 等 Kafka 兼容服务 |
| 数据库 | PostgreSQL、Supabase、Neon、Amazon RDS 和 Aurora、MySQL、MariaDB、MongoDB、Atlas、DocumentDB |
| 存储与检索 | AWS S3 及 S3 兼容存储（SeaweedFS、Ceph、Cloudflare R2）、供 DuckDB、Athena、Spark 使用的 Parquet、用于 RAG 的 pgvector |
| 调度 | Apache Airflow（示例 DAG）、cron 或任何脚本，通过 batch CLI 和 HTTP API |
| 模型 | 本地模型（Ollama）、任何 OpenAI 兼容端点、Claude 或 Azure OpenAI。评估可以使用另一个模型 |
| 可观测性 | OpenTelemetry：Grafana、Prometheus、VictoriaMetrics、Tempo、Elastic、Datadog 等 |
| 部署 | 目前为 Docker Compose；企业版提供带 Helm 和自动扩缩容的 Kubernetes |

## 准备评估了吗？

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[技术栈选型](stacks.md){ .md-button .md-button--primary }
[试用解析器](https://qaechi.github.io/qaechi-parser/){ .md-button }
[联系我们](enterprise.md){ .md-button }
</div>
