---
title: 部署与服务器配置
description: 为 qaechi 准备服务器、各模块的运行位置、各技术栈的最低和建议规格，以及支持的数据库。
---

# 部署与服务器配置

<p class="qaechi-motto">用发布标签固定版本，密钥不进 Git，<mark>API 只留在内网</mark>。</p>

## 准备服务器

| | 要求 |
|---|---|
| **操作系统** | 64 位 Linux，x86_64 或 arm64：Ubuntu 24.04 LTS、Debian 13、RHEL 或 Rocky 9 等。开发可用 macOS、Windows（WSL 2） |
| **容器** | 单台服务器用 Docker Engine 27+ 和 Compose v2；集群用 Kubernetes 1.30+ |
| **Python** | 3.11 至 3.13，仅在不使用镜像、直接安装软件包时需要 |
| **出站网络** | 构建时访问 PyPI 和 Docker Hub；使用付费 LLM 时访问其端点；本地模型只在首次下载时访问一次 Ollama 模型库。除此之外无需其他 |
| **存储** | SSD。Kafka 和数据库需要持久卷 |
| **时间** | 所有服务器启用 NTP（用于链路追踪和 Kafka 时间戳） |

除非你明确对外开放，所有端口都只放在内部网络中。

| 端口 | 服务 | 开放给 |
|---|---|---|
| 3100 | parser API | 仅你的应用（loopback 或私有网络）。绝不对互联网开放 |
| 3000 | Grafana | 运维人员 |
| 9092 | Kafka | 仅内部 |
| 5432、3306、27017 | PostgreSQL、MySQL、MongoDB | 仅内部 |
| 6379 | Redis | 仅内部 |
| 4318、8428、3200 | OTLP、VictoriaMetrics、Tempo | 仅内部 |
| 3200（主机） | batch coordinator API | 仅运维人员和 Airflow 等调度器（loopback 或私有网络）。在 qaechi-stack 中，Tempo 的 3200 只在技术栈内部网络 |
| 8333 | 对象存储的 S3 API（SeaweedFS，`lake` profile） | 仅内部 |

## 各模块的运行位置

| 模块 | 类型 | 安装方式 | 典型位置 |
|---|---|---|---|
| qaechi-parser（库） | 库 | `pip install qaechi-parser` | 你的 Python 应用内 |
| parser API | 服务器 | qaechi-stack 的镜像，或 `pip install "qaechi-parser[server,...]"` | 应用网络中，网关之后 |
| parser worker | 服务器 | 同一镜像，命令 `qaechi-parser worker` | CPU 节点；用副本扩展 |
| qaechi-sink | 服务器 | qaechi-stack 的镜像，或 `pip install "qaechi-sink[kafka,...]"` | 靠近你的数据库 |
| Kafka | 基础设施 | Apache Kafka 4.4（KRaft）或 Amazon MSK 等托管服务 | 私有子网 |
| 源文档 | 基础设施 | 文件夹、HTTP 对象存储，或通过 `qaechi-parser[s3]` 使用 AWS S3 及 S3 兼容存储（SeaweedFS、Ceph、Cloudflare R2） | API 和所有 worker 都能读取的位置 |
| 作业存储 | 基础设施 | PostgreSQL、MySQL、MongoDB，自建或托管 | 私有子网 |
| 结果缓存与调用限额 | 基础设施 | Redis 7+ 或兼容服务（Valkey、Amazon ElastiCache），由 API 和所有 worker 共享 | 私有子网 |
| 可观测性 | 基础设施 | VictoriaMetrics、Tempo、Grafana（qaechi-stack 自带）或你自己的 OTLP 后端 | 运维网络 |
| 批处理协调器 | 服务器 | qaechi-stack 的镜像，或 `pip install "qaechi-batch[server,s3,otel]"` | 靠近 Kafka 和数据库，每个部署一个 |
| 对象存储 | 基础设施 | AWS S3 或 S3 兼容存储；qaechi-stack 的 `lake` profile 使用 SeaweedFS | worker、协调器和 sink 都能读取的位置 |

## 服务器规格

以下是参考起点；非常大的 PDF 每个 worker 需要更多内存，OCR 每读取一页扫描件约多用 1 秒 CPU。请用 qaechi-stack 中的 `scripts/loadtest.py` 对你自己的文档进行测量。使用 `ollama` profile 时，模型还需要额外的内存，参见[模型选型](models.md#step-2)。

=== "按技术栈"

    | 技术栈 | 最低 | 建议 | 说明 |
    |---|---|---|---|
    | Library | 1 vCPU，1 GB 内存 | 2 vCPU，2 GB | 在你应用自身的资源范围内 |
    | Lite（单台服务器） | 2 vCPU，4 GB 内存，SSD 20 GB | 4 vCPU，8 GB，50 GB | 解析器、VictoriaMetrics、Tempo、Grafana |
    | Scale（单台服务器） | 4 vCPU，8 GB 内存，SSD 50 GB | 8 vCPU，16 GB，100 GB | 一个 Compose 项目包含全部；适合 PoC 和中等规模 |
    | Scale（生产环境） | 见下表 | | 拆分到多台服务器或集群 |

=== "按组件，生产环境"

    <span id="by-component-production"></span>

    | 组件 | 每个实例 | 数量 |
    |---|---|---|
    | parser API | 1 vCPU，1 GB | 2 个或以上，置于负载均衡器之后 |
    | worker 进程 | 1 vCPU，1 至 2 GB | 按需，最多为作业主题的分区数 |
    | qaechi-sink | 0.5 vCPU，512 MB | 1 至 2 |
    | Kafka broker | 2 vCPU，8 GB，SSD 100 GB | 3（或托管服务） |
    | 数据库 | 2 vCPU，8 GB，SSD 50 GB | 1 个主库加 1 个备库（或托管服务） |
    | Redis | 1 vCPU，2 GB | 1（或托管服务） |
    | 可观测性 | 2 vCPU，4 GB，SSD 50 GB | 1 |

## 数据库

通过 URL scheme 选择。同一个数据库既可以作为 parser 的作业存储（`QAECHI_DATABASE_URL`），也可以作为
sink 的写入目标（`QAECHI_SINK_TARGET`）。

| 数据库 | URL | 作业存储 | sink 目标 |
|---|---|---|---|
| PostgreSQL 14+、Amazon RDS、Aurora PostgreSQL、Neon、Cloud SQL | `postgresql://user:pass@host:5432/db` | 支持 | 支持 |
| Supabase | 控制台中的连接字符串加 `?sslmode=require`（直连和 pooler 均可） | 支持 | 支持 |
| MySQL 8.4+、MariaDB 11+、Aurora MySQL | `mysql://user:pass@host:3306/db`（托管服务加 `?ssl=true`） | 支持 | 支持 |
| MongoDB 7+、MongoDB Atlas、Amazon DocumentDB | `mongodb://...` 或 `mongodb+srv://...` | 支持 | 支持 |
| 通过 HTTPS 接收的你的应用 | `https://your-app/hooks/qaechi`（HMAC 签名） | | 支持 |
| 其他数据库 | 实现小巧的 `Store` 或 `Target` 接口 | 插件 | 插件 |

**证据向量**（qaechi-sink `vectors`）需要安装了 pgvector 0.8 及以上版本的 PostgreSQL，以及兼容
OpenAI 的嵌入 API。sink 为每个已验证的值保存一个向量，并附带引文和页码，因此搜索结果可以标明出处。
qaechi-stack 的 PostgreSQL 镜像已包含 pgvector。

## 运行一个技术栈

=== "Lite"

    ```bash
    git clone --branch 2026.12.15 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
    cp .env.example .env        # QAECHI_INTERNAL_TOKEN, GRAFANA_ADMIN_PASSWORD
    docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
    scripts/smoke.sh
    ```

    [快速开始](start.md)逐步讲解每一行，并带你读取第一份文档。

=== "Scale"

    ```bash
    git clone --branch 2026.12.15 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
    cp .env.example .env        # 设置密码和内部令牌
    docker compose --env-file versions.env --env-file .env -f stacks/scale/docker-compose.yml up -d --build --wait
    scripts/smoke.sh scale
    ```

    在 `.env` 中用 `COMPOSE_PROFILES` 开启额外组件：`lake` 增加 SeaweedFS 对象存储并把所有结果以 Parquet
    写入其中，`vectors` 把证据向量写入 pgvector（先设置嵌入 API），`sample-site` 在技术栈网络内
    启动一个小型静态站点，用来试用网页抓取。批处理协调器已包含在 Scale 技术栈中，
    参见 [Batch](stacks.md#batch)。

    要读取扫描的 PDF 页面和图片，在 `.env` 中设置 `QAECHI_PARSER_IMAGE_VARIANT=ocr`，再用 `--build` 重新启动：
    parser 和每个 worker 都会带上 Tesseract（韩语和英语数据），镜像约增加 90 MB。参见 [扫描文档](how-it-works.md#ocr)。

### 免费本地模型（Ollama） { #ollama }

Lite 和 Scale 都可以在技术栈内一起运行模型。文档不会离开你的网络，也没有 token 费用。在 `.env` 中加入：

```bash
COMPOSE_PROFILES=ollama          # 与其他 profile 一起：COMPOSE_PROFILES=lake,ollama
QAECHI_LLM_PROVIDER=ollama
QAECHI_LLM_MODEL=qwen3.8:27b     # 按 GPU 内存选择，参见模型选型
```

前两行要一起设置：profile 启动 Ollama，`QAECHI_LLM_PROVIDER` 让解析器（Scale 中还有所有 worker）使用它。首次
启动时，会在解析器启动前把模型下载到 `ollama-models` 卷（`qwen3.8:27b` 约 18 GB），之后的启动直接复用。

| 环境 | 设置 |
|---|---|
| NVIDIA GPU | 在技术栈文件后加上 `-f stacks/ollama-gpu.yml`。主机需要 NVIDIA Container Toolkit |
| 仅 CPU | 无需其他设置。只适合 `gemma4:e4b` 这样的小模型 |
| Mac，或主机上已有 Ollama | Mac 上的 Docker Desktop 无法把 GPU 传给容器。在主机上运行 Ollama，不启用该 profile，并设置 `QAECHI_OLLAMA_URL=http://host.docker.internal:11434` |

用 `docker compose ... exec parser qaechi-parser doctor` 检查模型连接。`OLLAMA_NUM_PARALLEL`（默认 `1`）
是 Ollama 服务器同时处理的请求数，所有解析器进程和 worker 共用。内存不足时调低 `QAECHI_OLLAMA_MAX_CTX`。
仪表盘的 **Model calls** 一行显示每个模型每分钟的 token 数和调用耗时。如何选择模型，参见[模型选型](models.md)。

## 版本 { #versions }

每个 qaechi-stack 版本都是一组一起测试过的确切版本。之后要启动相同的组合，checkout 对应的标签即可。

| qaechi-stack | qaechi-parser | qaechi-sink | qaechi-batch | qaechi-eval | qaechi-contracts | Schema | Java 模块 | qaechi-outbox |
|---|---|---|---|---|---|---|---|---|
| [2026.12.15](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.15) | 2.16.6 | 1.7.0 | 0.6.1 | 0.1.0 | 1.4.0 | v1 | 1.3.0 | 1.0.2 |
| [2026.12.14](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.14) | 2.16.4 | 1.7.0 | 0.6.1 | – | 1.4.0 | v1 | 1.3.0 | 1.0.2 |
| [2026.12.13](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.13) | 2.16.3 | 1.7.0 | 0.6.1 | – | 1.4.0 | v1 | 1.3.0 | 1.0.2 |
| [2026.12.12](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.12) | 2.15.0 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.3.0 | 1.0.2 |
| [2026.12.11](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.11) | 2.15.0 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.10](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.10) | 2.14.0 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.9](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.9) | 2.14.0 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.8](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.8) | 2.13.0 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.7](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.7) | 2.12.1 | 1.6.0 | 0.6.1 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.6](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.6) | 2.12.0 | 1.6.0 | 0.6.0 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.5](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.5) | 2.11.1 | 1.6.0 | 0.5.0 | – | 1.3.0 | v1 | 1.2.0 | 1.0.2 |
| [2026.12.4](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.4) | 2.10.0 | 1.5.0 | 0.5.0 | – | 1.2.0 | v1 | 1.1.0 | 1.0.2 |
| [2026.12.3](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.3) | 2.9.0 | 1.5.0 | 0.4.0 | – | 1.2.0 | v1 | 1.1.0 | 1.0.2 |
| [2026.12.2](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.2) | 2.7.1 | 1.4.0 | 0.3.0 | – | 1.1.0 | v1 | 1.0.2 | 1.0.2 |
| [2026.12.1](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.1) | 2.6.2 | 1.3.0 | 0.2.0 | – | 1.1.0 | v1 | – | – |
| [2026.12.0](https://github.com/qaechi/qaechi-stack/releases/tag/2026.12.0) | 2.6.0 | 1.3.0 | 0.2.0 | – | 1.1.0 | v1 | – | – |

模块之间只通过 qaechi-contracts 中的消息通信，因此在同一 schema 版本内，不同版本的模块可以协同工作。
较新的 qaechi-batch 搭配较旧的 parser 也能运行，只是结果中的运行 ID 和错误码字段为空。自行安装包时，
请用范围固定版本，例如 `qaechi-parser>=2.6,<3`。

Java 模块（`io.github.qaechi`，通过 BOM 统一版本）和 qaechi-outbox 放在业务应用中，而不是技术栈里。
这两列是该技术栈版本作为最新版本期间发布的最新版本；所有 1.x 都遵循 schema v1，因此可与上表每个版本协同工作。同样请按范围
固定版本，例如 `qaechi-bom` 1.x、`qaechi-outbox>=1.0,<2`。

用任何语言发布作业或读取结果时使用的 JSON Schema（v1）：
[作业请求](../schemas/v1/job-request.schema.json)、
[作业消息](../schemas/v1/job-message.schema.json)、
[结果事件](../schemas/v1/result-event.schema.json)、
[提取结果](../schemas/v1/extraction.schema.json)。

## 安全检查清单

!!! warning "上线前务必检查"

    - 不要把 parser API 暴露在互联网上。它信任持有内部令牌的调用方，请在前面放置你自己的认证。
    - 把密码和令牌放在密钥管理工具中，而不是镜像或 Git 里。
    - qaechi-stack 中的每个镜像都固定了版本并在 CI 中扫描；当 qaechi-stack 发布包含安全更新的版本时，请重新构建。
    - 在 Supabase 中，通过其 API 暴露 sink 的表之前，请先启用 Row Level Security。
    - 文档可能包含个人信息：解析器在每个作业后删除临时副本，日志中不会出现文档内容。
    - 模型在你的网络之外时，设置 `QAECHI_MASK_FOR_MODEL=external`（parser 的 `security` extra），让居民登记号等号码不随文档一起发出。参见[来自外部的文档](how-it-works.md#untrusted-documents)。
