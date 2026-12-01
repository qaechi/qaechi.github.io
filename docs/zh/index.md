---
title: qaechi Foundation
og_title: qaechi — 依据校验型文档抽取引擎
description: 带依据的文档抽取开源工具。抽取的每个值都附带原文引用和页码。从一个库开始，无需重写应用即可扩展到 Kafka 技术栈。
hide: [navigation, toc]
---

<div class="qaechi-hero" markdown>

<img class="qaechi-mark" src="../assets/brand/qaechi-avatar.svg" alt="qaechi 标志">

# qaechi

<p class="qaechi-say">读作 "catchy"</p>

==依据校验型==文档抽取引擎，开源。每个值都附带它所出自的原文引用和页码。

<div class="qaechi-actions" markdown>
[技术栈选型](stacks.md){ .md-button .md-button--primary }
[qaechi-parser 文档](https://qaechi.github.io/qaechi-parser/){ .md-button }
[:fontawesome-brands-python: PyPI](https://pypi.org/project/qaechi-parser/){ .md-button }
[:fontawesome-brands-github: GitHub](https://github.com/qaechi){ .md-button }
</div>

</div>

## 产品优势

AI 能读文档，却无法告诉你它读的是哪里。qaechi **为每个值返回原文引用和页码**，核对引用确实存在于
文档中，没有依据时宁可留空也不猜测。

- **每个值都有依据**，并与原文核对
- **结构化或非结构化**，同一个引擎、同一种结果格式
- 从 Python 库到 Kafka worker 池，**同一套 API**
- **你自己的基础设施**：你的数据库、云和模型，Apache-2.0

[为什么选择 qaechi](why.md)

<div class="qaechi-overview">
<img src="../assets/concept/qaechi-overview-zh.svg" alt="qaechi 概览：结构化与非结构化文档由 qaechi-parser 抽取，每个值都经过依据校验，只有已验证的值进入 RAG 索引和业务数据库" width="1090" height="600" loading="lazy">
</div>

## 从小处开始，无需重写即可扩展

所有技术栈使用相同的 API 和消息，升级只是改配置，而不是重写。

<div class="qaechi-stack-table" markdown>

| 技术栈 | 适用 | 需要运行 |
|---|---|---|
| [Library](stacks.md#library) | 一个 Python 应用 | 无：`pip install qaechi-parser` |
| [Lite](stacks.md#lite) | 团队，每天最多数千份 | 一台小服务器上的解析服务和仪表盘 |
| [Scale](stacks.md#scale) | 多个系统，持续大量 | API、worker、Kafka、你的数据库、sink |
| [Enterprise](enterprise.md) | 核心业务，受监管数据 | Scale 加上 outbox、CDC、私有 LLM、Kubernetes |

</div>

各技术栈的最低 CPU、内存、磁盘、操作系统和 Python 版本：[技术栈选型](stacks.md#requirements)

## 文档如何流转

<div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

```mermaid
flowchart LR
  A["你的应用<br/>发送文档"] --> B["qaechi-parser<br/>读取并抽取"]
  B --> C["每个值附带<br/>引用和页码"]
  C --> D{"审核或<br/>采纳"}
  D --> E["你的数据库、<br/>ERP 或 RAG 索引"]
```

</div>

解析器负责**提议**，由你的应用来决定。没有依据的值会留空返回，而不是被猜出来。
[系统架构](how-it-works.md)

## 项目

| 仓库 | 作用 |
|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | 抽取引擎：库、CLI、HTTP 服务、Kafka worker。[文档](https://qaechi.github.io/qaechi-parser/) · [PyPI](https://pypi.org/project/qaechi-parser/) |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack) | 开箱即用的 Lite、Scale 技术栈。Kafka、PostgreSQL、Redis、Grafana、安全扫描、压测 |
| [qaechi-sink](https://github.com/qaechi/qaechi-sink) | 把已完成作业的值和依据写入 PostgreSQL、Supabase、MySQL、MongoDB 或 webhook |
| [qaechi-contracts](https://github.com/qaechi/qaechi-contracts) | 所有模块共用的消息和 API 模式（Python 模型、JSON Schema） |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples) | Python、Node.js、TypeScript、Java 示例应用 |

## 路线图

| 阶段 | 内容 | 状态 |
|---|---|---|
| 0. 正式发布 | qaechi-parser 发布到 PyPI，附带签名的来源证明 | 完成 (2.0) |
| A. 可观测性 | OpenTelemetry 指标和链路追踪，带 Grafana 的 Lite 技术栈 | 完成 (2.1) |
| B. 扩展 | Kafka 队列模式和 worker，PostgreSQL、MySQL、MongoDB 存储，contracts、sink、压测，基于 Redis 的结果缓存和共享 LLM 调用限额 | 完成 (2.4) |
| C. 批处理 | 批处理协调器、进度和报告、Parquet 和 pgvector 输出 | 下一阶段 |
| D. 企业版 | 面向 Spring Boot 和 Python 的 transactional outbox、CDC、Kibana、Helm、Maven Central | 下一阶段 |

## 联系方式

- 问题和想法：[GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- 缺陷和需求：[Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- 安全：[私下报告](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- 企业采用：[ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=qaechi%20enterprise)
