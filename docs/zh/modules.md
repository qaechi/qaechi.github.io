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
  end
  subgraph servers["在你的服务器上"]
    api["parser API"]
    w["parser worker"]
    sink["qaechi-sink"]
  end
  subgraph infra["你运维或采购的基础设施"]
    k[("Kafka")]
    db[("PostgreSQL, MySQL<br/>或 MongoDB")]
    obs["VictoriaMetrics, Tempo,<br/>Grafana"]
  end
  con -. "相同的消息" .- api
  api --> k --> w
  w --> db
  k --> sink --> db
  api & w & sink -. "指标、链路追踪" .-> obs
```

</div>

## 库

| 模块 | 安装 | 提供 |
|---|---|---|
| **qaechi-parser** | `pip install "qaechi-parser[parse]"` | 在进程内解析：`parse_file(path, doc_type)` 返回附带引用和页码的值 |
| <a id="contracts"></a>**qaechi-contracts** | `pip install qaechi-contracts` | 消息和 API 模型（Python），以及任何语言都能使用的 [JSON Schema](../schemas/v1/job-message.schema.json)。模块之间兼容性的基准 |
| qaechi-client <span class="badge badge--plan">计划中</span> | PyPI、Maven、npm | HTTP 和 Kafka 用同一个客户端；一项设置即可从 Lite 切换到 Scale |
| qaechi-outbox <span class="badge badge--plan">计划中</span> | Spring Boot starter、PyPI | 在一个事务中保存业务变更和解析请求 |

## 服务器

| 模块 | 命令 | 运行位置 | 扩展方式 |
|---|---|---|---|
| **parser API** | `qaechi-parser serve` | 靠近你的应用、位于网关之后的容器或服务 | 负载均衡器后的副本（使用数据库时无状态） |
| **parser worker** | `qaechi-parser worker --processes N` | CPU 节点上的容器 | 每副本进程数 x 副本数，最多为主题分区数 |
| **qaechi-sink** | `qaechi-sink run` | 靠近你的数据库的容器 | 副本（同一消费者组） |
| 批处理协调器 <span class="badge badge--plan">计划中</span> | `qaechi-batch serve` | 运行期间的容器 | 每次运行一个 |

预先连接好全部组件的技术栈：[qaechi-stack](https://github.com/qaechi/qaechi-stack)

## qaechi-parser 的 extras

| Extra | 增加的内容 |
|---|---|
| *（无）* | 引擎：CSV 和文本、解析器插件 |
| `parse` | PDF、PPTX、XLSX、HTTP 来源 |
| `llm` | LLM 抽取和评级（任何 OpenAI 兼容端点，包括本地模型） |
| `server` | HTTP API |
| `otel` | OpenTelemetry 指标和链路追踪 |
| `kafka` | 队列模式：worker 和 API 的发布 |
| `postgres`、`mysql`、`mongodb` | 共享的作业和结果存储；只安装你在用的那一个 |

## 每项功能需要哪些模块

| 我想要 | 模块 | 基础设施 | 技术栈 |
|---|---|---|---|
| 在我的 Python 应用中解析文件 | qaechi-parser `[parse]` | 无 | Library |
| 用 LLM 带依据地抽取任何类型的文档 | qaechi-parser `[llm]` | LLM 端点（云端或本地） | 全部 |
| 从 Java、Node.js 等通过 HTTP 调用 | qaechi-parser `[server]` | 1 台服务器 | Lite |
| 查看处理量、延迟和依据质量 | `[otel]` 和仪表盘 | VictoriaMetrics、Tempo、Grafana | Lite 及以上 |
| 重启后保留作业和结果 | `[postgres]`、`[mysql]` 或 `[mongodb]` | 你的数据库 | Lite 及以上 |
| 用大量 worker 处理大批量 | `[kafka]` 加一个数据库 extra | Kafka、数据库 | Scale |
| 自动把结果送入我的数据库或应用 | qaechi-sink | Kafka、你的数据库或 webhook | Scale |
| 从其他服务或语言发布作业 | qaechi-contracts（模式） | Kafka | Scale |
| 绝不丢失属于业务事务的请求 | outbox 和 CDC relay <span class="badge badge--plan">计划中</span> | Kafka、CDC | Enterprise |
| 一次性或每晚导入大量文档 | 批处理协调器 <span class="badge badge--plan">计划中</span> | Kafka、对象存储 | Batch |
| 让文档和模型留在我的网络内 | `[llm]` 加本地模型 | GPU 或 CPU 推理服务器 | Enterprise |
