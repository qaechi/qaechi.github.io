---
title: 选择技术栈
description: 从 Python 库到带 worker 池的 Kafka 技术栈，应该运行哪些 Qaechi 模块，以及何时联系我们洽谈企业版。
---

# 选择技术栈

选择能满足当前需求的最小技术栈。所有技术栈使用相同的 API 和消息（[qaechi-contracts](modules.md#contracts)），
所以升级时应用代码不需要改动。

| | Library | Lite | Scale | Batch | Enterprise |
|---|---|---|---|---|---|
| **适用** | 一个 Python 应用 | 团队、PoC、内部工具 | 多个系统，持续大量 | 大批量一次性或夜间导入 | 核心业务 |
| **处理量** | 每次几份 | 每天最多数千份 | 每天数万份以上 | 每次数十万份 | 不限 |
| **需要运行** | 无 | 1 个解析服务和仪表盘 | API、worker、Kafka、数据库、sink | 协调器、worker、Kafka、存储 | Scale 加 outbox、CDC、Kubernetes |
| **服务器** | 应用所在服务器 | 1 台小服务器 | 1 台大服务器或多台 | 多台，仅运行期间 | 你的平台 |
| **状态** | 可用 | 可用 | 可用 | 计划中 | [联系我们](enterprise.md) |

## 最低要求 { #requirements }

| | Library | Lite | Scale，单台服务器 | Scale，生产环境 |
|---|---|---|---|---|
| **操作系统** | Linux、macOS、Windows | 64 位 Linux，x86_64 或 arm64：Ubuntu 22.04+、Debian 12+、RHEL 或 Rocky 9+（开发时可用 macOS、WSL 2 下的 Windows） | 同 Lite | 相同，或 Kubernetes 1.30+ |
| **Python** | 3.11 及以上（已在 3.11、3.12、3.13 上测试） | 不需要：镜像自带 Python 3.13 | 不需要 | 不需要 |
| **容器** | 无 | Docker Engine 27+ 和 Compose v2 | Docker Engine 27+ 和 Compose v2 | Docker 或 Kubernetes 1.30+ |
| **CPU** | 1 vCPU | 2 vCPU（建议 4） | 4 vCPU（建议 8） | 按组件，见[部署与服务器](deploy.md#by-component-production) |
| **内存** | 1 GB | 4 GB（建议 8） | 8 GB（建议 16） | 按组件 |
| **磁盘** | 可用 1 GB | SSD 20 GB（建议 50） | SSD 50 GB（建议 100） | 按组件，SSD |
| **网络** | 仅在使用 LLM 路径时需要 LLM 端点 | 构建时另需 PyPI 和 Docker Hub | 同 Lite | 相同，若使用托管 Kafka 和数据库则还需其地址 |

以上是以解析器路径为基准的起点。大型 PDF 每个 worker 需要更多内存。请用
[qaechi-stack](https://github.com/qaechi/qaechi-stack) 中的 `scripts/loadtest.py` 对你自己的文档进行测量。
端口、部署位置和生产规格：[部署与服务器](deploy.md)

## Library { #library }

**适用场景：** 一个 Python 应用自己解析文档并等待结果。

<div class="qaechi-diagram" data-hint="左右滑动查看完整图示" markdown>

```mermaid
flowchart LR
  app["你的 Python 应用"] -- "qp.parse(file)" --> lib["qaechi-parser<br/>（同一进程内）"]
  lib --> res["附带引用和<br/>页码的值"]
  res --> app
```

</div>

1. `pip install "qaechi-parser[parse]"`（LLM 抽取需另加 `llm`）。
2. 调用 `qaechi.parser.parse_file(path, doc_type)`，得到一个 `Extraction`。
3. 按你的方式保存。

无需运行其他东西。当其他语言或服务需要调用，或你想在仪表盘上查看处理量和质量时，就升级到 Lite。

## Lite { #lite }

**适用场景：** 多个应用或一个小团队通过 HTTP 发送文档，并希望看到解析器在做什么。

<div class="qaechi-diagram" data-hint="左右滑动查看完整图示" markdown>

```mermaid
flowchart LR
  subgraph yours["你这一侧"]
    app["任意语言的应用"]
  end
  subgraph lite["Lite 技术栈，1 台服务器"]
    api["qaechi-parser<br/>HTTP 服务"]
    obs["指标、链路追踪、<br/>Grafana 仪表盘"]
  end
  app -- "1. POST /jobs" --> api
  api -- "2. 立即返回 jobId" --> app
  app -- "3. GET /jobs/{id}, /results/{id}" --> api
  api -. "指标和链路追踪" .-> obs
```

</div>

1. 应用提交作业后立即拿到作业 ID，解析在后台进行。
2. 查询作业状态后读取结果：每个值都附带引用和页码。
3. 仪表盘显示每分钟作业数、p95，以及依据已核实的值所占比例。

**运行：** [qaechi-stack](https://github.com/qaechi/qaechi-stack) 中的 `stacks/lite`。结果默认保存在内存中；
设置 `QAECHI_DATABASE_URL` 可保存到 PostgreSQL、MySQL 或 MongoDB。

## Scale { #scale }

**适用场景：** 文档全天从多个系统涌入，单个进程跟不上，或者结果需要不经轮询直接进入你的数据库。

<div class="qaechi-diagram" data-hint="左右滑动查看完整图示" markdown>

```mermaid
flowchart LR
  app["你的应用"]
  db[("你的数据库<br/>PostgreSQL, Supabase,<br/>MySQL, MongoDB<br/>或 webhook")]
  subgraph scale["Scale 技术栈"]
    api["parser API"]
    jobs[("Kafka<br/>作业")]
    w["worker x N"]
    results[("Kafka<br/>结果")]
    sink["qaechi-sink"]
  end
  app -- "1. POST /jobs" --> api
  api -- "2. 发布" --> jobs
  jobs --> w
  w -- "3. 结果事件" --> results
  results --> sink
  sink -- "4. 值和依据" --> db
```

</div>

1. 应用像以前一样提交作业。API 保存作业并发布到 Kafka。
2. 一组 worker 进程并行解析。想更快就增加副本。
3. 每个完成的作业都会产生一个结果事件，任何服务都可以订阅。
4. **qaechi-sink** 把值、页码和引用写入你的数据库，或调用你的 webhook。
5. 你的应用在它平时读取数据的地方读取结果。

重复投递的消息会被跳过，处理中崩溃的作业会有限次重试，无法读取的消息进入死信主题。
详情见[工作原理](how-it-works.md#scale)。

**运行：** [qaechi-stack](https://github.com/qaechi/qaechi-stack) 中的 `stacks/scale`。生产环境请连接托管的
Kafka（例如 Amazon MSK）和托管数据库。

## Batch <span class="badge badge--plan">计划中</span> { #batch }

**适用场景：** 一次性或每晚导入大量文档，例如构建 RAG 索引。

<div class="qaechi-diagram" data-hint="左右滑动查看完整图示" markdown>

```mermaid
flowchart LR
  m["清单<br/>（10 万个文件）"] --> c["批处理协调器"]
  c -- "拆分" --> jobs[("Kafka 作业")]
  jobs --> w["worker x N<br/>（运行期间扩容）"]
  w --> results[("结果")]
  results --> c
  results --> sink["sink"] --> out[("Parquet, pgvector,<br/>你的数据库")]
  c --> rep["进度和<br/>最终报告"]
```

</div>

与 Scale 相同的 worker 和 sink，再加上一个拆分清单、跟踪进度并生成报告的协调器。计划在阶段 C 提供。

## Enterprise { #enterprise }

**适用场景：** 解析请求是业务事务（订单、理赔、合同）的一部分，绝不能丢失；或者数据不能离开你的网络。

<div class="qaechi-diagram" data-hint="左右滑动查看完整图示" markdown>

```mermaid
flowchart LR
  subgraph svc["你的服务，一个事务"]
    biz["业务记录<br/>（订单、理赔）"]
    out["outbox 记录<br/>（解析请求）"]
  end
  svc --> cdc["CDC relay<br/>(Eventuate, Debezium)"]
  cdc --> jobs[("Kafka 作业")]
  jobs --> w["worker x N"]
  w --> results[("结果")]
  results --> sink["sink"] --> back[("你的数据库")]
```

</div>

业务变更和解析请求一起提交，由 CDC 发布请求。没有双写，就不会丢失请求。另外可加上私有 LLM、
按队列积压自动扩缩容的 Kubernetes 和 ELK。[联系我们](enterprise.md)
