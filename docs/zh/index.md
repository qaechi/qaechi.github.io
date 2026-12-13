---
title: qaechi Foundation
og_title: qaechi — 依据校验型文档抽取引擎
description: 带依据的文档抽取开源工具。抽取的每个值都附带原文引用和页码。从一个库开始，无需重写应用即可扩展到 Kafka 技术栈。
hide: [navigation, toc]
---

<div class="qaechi-vhero" markdown>
<div class="qaechi-vhero__text" markdown>

# 每个值都带着出处返回

<p class="qaechi-say">读作 "catchy"</p>

<p lang="zh">放入合同、发票或韩国公文(HWPX)，qaechi 会抽取所需的值，并为每个值附上原文句子和页码。视频按实际使用顺序展示一个用 qaechi 做的审核应用。</p>

<div class="qaechi-actions" markdown>
[:material-rocket-launch: 快速开始（Lite）](start.md){ .md-button .md-button--primary }
[技术栈选型](stacks.md){ .md-button }
</div>

<p class="qaechi-free" markdown="span">所有技术栈均为开源，免费使用。需要大规模运行或在企业中部署时，请通过[部署咨询](enterprise.md#inquiry)联系我们。</p>

<div class="qaechi-links" markdown>
[:fontawesome-brands-github:](https://github.com/qaechi "GitHub"){ aria-label="GitHub" }
[:fontawesome-brands-python:](https://pypi.org/project/qaechi-parser/ "PyPI"){ aria-label="PyPI" }
[:simple-apachemaven:](https://central.sonatype.com/namespace/io.github.qaechi "Maven Central"){ aria-label="Maven Central" }
[:fontawesome-brands-instagram:](https://www.instagram.com/legacyadaptor/ "Instagram @legacyadaptor"){ aria-label="Instagram @legacyadaptor" }
[:fontawesome-brands-threads:](https://www.threads.com/@legacyadaptor "Threads @legacyadaptor"){ aria-label="Threads @legacyadaptor" }
</div>

</div>
<figure class="qaechi-vhero__demo">
<div class="qaechi-browser"><div class="qaechi-browser__bar" aria-hidden="true"><b></b><b></b><b></b><span>review.example.com/documents/new</span></div><video class="qaechi-vhero__video" muted playsinline loop preload="auto" poster="../assets/home/demo_desktop_zh_poster.jpg" src="../assets/home/demo_desktop_zh.mp4" aria-label="在审核应用中上传文档后值被填入、每个值都显示原文句子和页码，AI 评估模型将值与原文核对并回答与依据一致，之后按金额和条款内容检索已保存的值，无需打开原文即可连同依据一起找到的视频"></video></div>
<div class="qaechi-chapters" role="group" aria-label="视频片段"><button type="button" data-i="0"><i><b></b></i>上传</button><button type="button" data-i="1"><i><b></b></i>抽取</button><button type="button" data-i="2"><i><b></b></i>AI 评估</button><button type="button" data-i="3"><i><b></b></i>核对依据</button><button type="button" data-i="4"><i><b></b></i>留空</button><button type="button" data-i="5"><i><b></b></i>保存</button><button type="button" data-i="6"><i><b></b></i>检索</button></div>
<figcaption>用 qaechi API 做的审核应用示例。公司名、金额和文档内容均为示例。</figcaption>
</figure>
</div>

<div class="qaechi-feats">
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:208%;--l:-108%;--t:-22%"><video data-from="11" data-to="14" muted playsinline preload="metadata" src="../assets/home/demo_desktop_zh.mp4" aria-hidden="true"></video></div><h3>点一下，原文就出现</h3><p>点值旁边的 page 3，作为依据的原文句子就会显示在该值下方。</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:185%;--l:-90%;--t:-54%"><video data-from="14" data-to="17" muted playsinline preload="metadata" src="../assets/home/demo_desktop_zh.mp4" aria-hidden="true"></video></div><h3>没有依据就留空</h3><p>文档里没写的值不会被猜测，而是标为“无依据”留空。</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:178%;--l:-73%;--t:-44%"><video data-from="8.4" data-to="10" muted playsinline preload="metadata" src="../assets/home/demo_desktop_zh.mp4" aria-hidden="true"></video></div><h3>AI 再评一次</h3><p>AI 评估模型把各个值与原文比对，用 yes 或 no 回答依据是否成立。原文比对另外还按规则检查一遍。</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:145%;--l:-27%;--t:-15%"><video data-from="19.8" data-to="20.8" muted playsinline preload="metadata" src="../assets/home/demo_desktop_zh.mp4" aria-hidden="true"></video></div><h3>连同依据一起保存</h3><p>批准的值连同出处文档和页码一起写入业务数据库。</p></div>
</div>

<div class="qaechi-both">
<div class="qaechi-both__text"><h2 class="qaechi-both__title">电脑和手机上是同样的依据</h2><p lang="zh">结果只有一种格式，所以无论做什么界面，每个值都带着同样的句子和页码。</p><p class="qaechi-both__note">两个界面都是用 qaechi API 做的示例。</p></div>
<div class="qaechi-both__devs"><div class="qaechi-browser"><div class="qaechi-browser__bar" aria-hidden="true"><b></b><b></b><b></b><span>review.example.com</span></div><video muted playsinline loop preload="metadata" poster="../assets/home/demo_desktop_zh_poster.jpg" src="../assets/home/demo_desktop_zh.mp4" aria-hidden="true"></video></div><div class="qaechi-phone"><video muted playsinline loop preload="metadata" poster="../assets/home/demo_mobile_zh_poster.jpg" src="../assets/home/demo_mobile_zh.mp4" aria-hidden="true"></video></div></div>
</div>

## 免费自行运行，规模变大时我们一起 { #plans }

<div class="qaechi-plans" markdown>

<div class="qaechi-plan" markdown>

<p class="qaechi-plan__tag"><span>license</span><span>免费</span></p>

### 自行运行

从 Library 到 Batch，所有技术栈均为开源。用于公司业务和大量处理也不收费。

- 完整的 Library、Lite、Scale、Batch 技术栈
- 每次发布都附带经过验证的版本组合
- 通过文档和 GitHub Discussions 获得支持

[快速开始（Lite）](start.md){ .md-button .md-button--primary }

</div>

<div class="qaechi-plan qaechi-plan--together" markdown>

<p class="qaechi-plan__tag"><span>support</span><span>部署咨询</span></p>

### 一起建设

规模超出自行运行的能力，或要把 qaechi 用于核心业务时，我们从设计、建设到运维全程参与。

- 与业务事务联动的零丢失请求处理
- 内网隔离、私有 LLM、Kubernetes 扩展
- 基于真实文档的容量评估
- 技术支持与故障响应

[部署咨询](enterprise.md#inquiry){ .md-button }

</div>

</div>

### 这些情况请联系我们 { #when-to-contact }

<div class="qaechi-when" markdown>

- 文档持续大量进入，需要提前评估处理量和服务器配置
- 需要与 ERP、文档管理系统等核心系统集成
- 处理受监管数据，需要在内网隔离环境或用私有 LLM 运行
- 运行中需要故障响应和技术支持

</div>

## 产品优势

AI 能读文档，却无法告诉你它读的是哪里。qaechi **为每个值返回原文引用和页码**，核对引用确实存在于
文档中，没有依据时宁可留空也不猜测。

- **每个值都有依据**，并与原文核对
- **结构化或非结构化**，同一个引擎、同一种结果格式
- 从 Python 库到 Kafka worker 池，**同一套 API**
- **你自己的基础设施**：你的数据库、云和模型，Apache-2.0

[为什么选择 qaechi](why.md)

<!-- overview:start -->
<!-- Written by tools/make_overview.py: edit CARDS there. -->
<div class="qaechi-overview" data-label="qaechi 技术栈">
<img src="../assets/concept/qaechi-stack-library-zh.svg" alt="qaechi Library：业务应用把 qaechi-parser 作为 Python 库调用，抽取的每个值都经过依据校验，只有已验证的值进入 RAG 索引和业务数据库" width="1090" height="680" loading="lazy" data-name="Library" data-tag="Python 库">
<img class="is-default" src="../assets/concept/qaechi-stack-lite-zh.svg" alt="qaechi Lite：在一台服务器上增加 parser API 和仪表盘，业务应用通过 API 请求抽取" width="1090" height="680" loading="lazy" data-name="Lite" data-tag="单台服务器运行">
<img src="../assets/concept/qaechi-stack-scale-zh.svg" alt="qaechi Scale：增加 Kafka、parser workers 和 qaechi-sink，持续处理大量文档，sink 写入业务数据库和 RAG 索引" width="1090" height="680" loading="lazy" data-name="Scale" data-tag="大规模常态处理">
<img src="../assets/concept/qaechi-stack-batch-zh.svg" alt="qaechi Batch：qaechi-batch 把整个文档归档或抓取的网页送入 Kafka 并为每次运行生成报告，qaechi-sink 也写入 Parquet 数据湖" width="1090" height="680" loading="lazy" data-name="Batch" data-tag="文档归档批量处理">
<img src="../assets/concept/qaechi-stack-enterprise-zh.svg" alt="qaechi Enterprise：与业务事务一起提交的解析请求经 CDC relay 无丢失地送达 Kafka，在 Kubernetes 上自动扩缩的 parser workers 使用内部 LLM；不显示具体配置" width="1090" height="680" loading="lazy" data-name="Enterprise" data-tag="与事务联动的大规模处理">
</div>
<!-- overview:end -->

## 从小处开始，无需重写即可扩展

所有技术栈使用相同的 API 和消息，升级只是改配置，而不是重写。

<div class="qaechi-stack-table" markdown>

| 技术栈 | 适用 | 需要运行 | 支持 |
|---|---|---|---|
| [Library](stacks.md#library) | 一个 Python 应用 | 无：`pip install qaechi-parser` | 免费，社区 |
| [Lite](stacks.md#lite) | 团队，每天最多数千份 | 一台小服务器上的解析服务和仪表盘 | 免费，社区 |
| [Scale](stacks.md#scale) | 多个系统，持续大量 | API、worker、Kafka、你的数据库、sink | 免费，社区 |
| [Batch](stacks.md#batch) | 整个文档归档，一次性或每晚 | Scale 加上 batch coordinator 和对象存储 | 免费，社区 |
| [Enterprise](enterprise.md) | 核心业务，受监管数据 | Scale 加上 无丢失业务集成、私有 LLM、Kubernetes | 部署咨询 |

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

## 常见问题 { #faq }

??? question "真的免费吗？可以用于公司业务吗？"

    可以。所有技术栈均为开源，用于公司业务和商业用途都免费。许可证对处理量和用户数没有限制。

??? question "如何获得支持？"

    自行运行时，可通过文档、[GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions) 和 [Issues](https://github.com/qaechi/qaechi-parser/issues) 获得支持。需要建设、运维支持或故障响应时，请通过[部署咨询](enterprise.md#inquiry)联系我们。

??? question "什么时候联系比较好？"

    可以先用 Lite 自行开始。出现[这些情况请联系我们](#when-to-contact)中的情况时再联系即可。沿用同一套 API，无需重写即可扩展。

## 项目

| 仓库 | 作用 |
|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | 抽取引擎：库、CLI、HTTP 服务、Kafka worker。读取 PDF、PPTX、XLSX、DOCX、HWPX（韩国 Hancom Office）、HTML、CSV，开启 OCR 后也能读取扫描件和图片。每个值都附带 `quote` 和 `page`。[文档](https://qaechi.github.io/qaechi-parser/)、[PyPI](https://pypi.org/project/qaechi-parser/) |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack) | 开箱即用的 Lite、Scale 技术栈。Kafka、带 pgvector 的 PostgreSQL、Redis、Grafana、可选的 SeaweedFS 数据湖、安全扫描、压测。每个版本都是一组经过测试的版本组合 |
| [qaechi-sink](https://github.com/qaechi/qaechi-sink) | 把已完成作业的值和依据写入 PostgreSQL、Supabase、MySQL、MongoDB、webhook 或 S3 中的 Parquet 文件；还把用于 RAG 的依据向量写入 pgvector，并输出 OpenTelemetry 指标、[PyPI](https://pypi.org/project/qaechi-sink/) |
| [qaechi-batch](https://github.com/qaechi/qaechi-batch) | 对整个文档归档进行提取：负责每次运行的节奏控制、重试和报告的 coordinator，以及从脚本或 Airflow 启动运行的客户端和 CLI，以及把网页抓取后交给运行的爬虫、[PyPI](https://pypi.org/project/qaechi-batch/)、[Batch 技术栈](stacks.md#batch) |
| [qaechi-contracts](https://github.com/qaechi/qaechi-contracts) | 所有模块共用的消息和 API 模式（Python 模型、JSON Schema） |
| [qaechi-java](https://github.com/qaechi/qaechi-java) | 面向 Java 17 及以上的库：契约记录、解析器 HTTP 客户端、事务性 outbox，以及两者的 Spring Boot starter。一个 BOM 统一版本。[Maven Central](https://central.sonatype.com/namespace/io.github.qaechi) |
| [qaechi-outbox](https://github.com/qaechi/qaechi-outbox) | 在同一事务中保存业务数据变更和解析请求（PostgreSQL、MySQL），请求不会在发往 Kafka 途中丢失。与 Java outbox 共用同一张表。[PyPI](https://pypi.org/project/qaechi-outbox/) |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples) | Python、Node.js、TypeScript、Java 示例应用，以及按计划运行 qaechi-batch 的 Airflow DAG（包括抓取站点的 DAG） |

## 联系方式

- 问题和想法：[GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- 缺陷和需求：[Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- 安全：[私下报告](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- 短视频和新帖子：[Instagram](https://www.instagram.com/legacyadaptor/)、[Threads](https://www.threads.com/@legacyadaptor)（@legacyadaptor）
- 企业采用：[ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=qaechi%20enterprise)
