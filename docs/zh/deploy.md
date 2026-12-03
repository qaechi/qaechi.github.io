---
title: 部署与服务器配置
description: 为 qaechi 准备服务器、各模块的运行位置、各技术栈的最低和建议规格，以及支持的数据库。
---

# 部署与服务器配置

## 准备服务器

| | 要求 |
|---|---|
| **操作系统** | 64 位 Linux，x86_64 或 arm64：Ubuntu 24.04 LTS、Debian 13、RHEL 或 Rocky 9 等。开发可用 macOS、Windows（WSL 2） |
| **容器** | 单台服务器用 Docker Engine 27+ 和 Compose v2；集群用 Kubernetes 1.30+ |
| **Python** | 3.11 至 3.13，仅在不使用镜像、直接安装软件包时需要 |
| **出站网络** | 构建时访问 PyPI 和 Docker Hub；使用 LLM 时访问 LLM 端点。除此之外无需其他 |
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

## 各模块的运行位置

| 模块 | 类型 | 安装方式 | 典型位置 |
|---|---|---|---|
| qaechi-parser（库） | 库 | `pip install qaechi-parser` | 你的 Python 应用内 |
| parser API | 服务器 | qaechi-stack 的镜像，或 `pip install "qaechi-parser[server,...]"` | 应用网络中，网关之后 |
| parser worker | 服务器 | 同一镜像，命令 `qaechi-parser worker` | CPU 节点；用副本扩展 |
| qaechi-sink | 服务器 | qaechi-stack 的镜像，或 `pip install "qaechi-sink[kafka,...]"` | 靠近你的数据库 |
| Kafka | 基础设施 | Apache Kafka 4.4（KRaft）或 Amazon MSK 等托管服务 | 私有子网 |
| 源文档 | 基础设施 | 文件夹、HTTP 对象存储，或通过 `qaechi-parser[s3]` 使用 AWS S3 及 S3 兼容存储（MinIO、Cloudflare R2） | API 和所有 worker 都能读取的位置 |
| 作业存储 | 基础设施 | PostgreSQL、MySQL、MongoDB，自建或托管 | 私有子网 |
| 结果缓存与调用限额 | 基础设施 | Redis 7+ 或兼容服务（Valkey、Amazon ElastiCache），由 API 和所有 worker 共享 | 私有子网 |
| 可观测性 | 基础设施 | VictoriaMetrics、Tempo、Grafana（qaechi-stack 自带）或你自己的 OTLP 后端 | 运维网络 |

## 服务器规格

以下是参考起点；非常大的 PDF 每个 worker 需要更多内存。请用 qaechi-stack 中的 `scripts/loadtest.py` 对你自己的文档进行测量。

### 按技术栈

| 技术栈 | 最低 | 建议 | 说明 |
|---|---|---|---|
| Library | 1 vCPU，1 GB 内存 | 2 vCPU，2 GB | 在你应用自身的资源范围内 |
| Lite（单台服务器） | 2 vCPU，4 GB 内存，SSD 20 GB | 4 vCPU，8 GB，50 GB | 解析器、VictoriaMetrics、Tempo、Grafana |
| Scale（单台服务器） | 4 vCPU，8 GB 内存，SSD 50 GB | 8 vCPU，16 GB，100 GB | 一个 Compose 项目包含全部；适合 PoC 和中等规模 |
| Scale（生产环境） | 见下表 | | 拆分到多台服务器或集群 |

### 按组件，生产环境 { #by-component-production }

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

## 运行一个技术栈

```bash
git clone https://github.com/qaechi/qaechi-stack && cd qaechi-stack
cp .env.example .env        # 设置密码和内部令牌
docker compose --env-file versions.env --env-file .env -f stacks/scale/docker-compose.yml up -d --build --wait
scripts/smoke.sh scale
```

## 安全检查清单

- 不要把 parser API 暴露在互联网上。它信任持有内部令牌的调用方，请在前面放置你自己的认证。
- 把密码和令牌放在密钥管理工具中，而不是镜像或 Git 里。
- qaechi-stack 中的每个镜像都固定了版本并在 CI 中扫描；当 qaechi-stack 发布包含安全更新的版本时，请重新构建。
- 在 Supabase 中，通过其 API 暴露 sink 的表之前，请先启用 Row Level Security。
- 文档可能包含个人信息：解析器在每个作业后删除临时副本，日志中不会出现文档内容。
