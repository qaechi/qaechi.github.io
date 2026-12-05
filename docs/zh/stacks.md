---
title: 技术栈选型
description: 按处理量和运行环境选择 qaechi 技术栈：各技术栈的最低配置、所需模块及其部署服务器，以及何时洽谈企业版。
---

# 技术栈选型

<p class="qaechi-motto">所有技术栈使用同一套 API。代码不变，<mark>只改变规模</mark>。</p>

请从满足当前需求的最小技术栈开始。所有技术栈使用相同的 API 和相同的消息规范
（[qaechi-contracts](modules.md#contracts)），升级到更高的技术栈时，应用代码无需改动。

## 技术栈对比与最低配置 { #requirements }

<div class="qaechi-matrix" markdown="0">
<table>
<thead>
<tr><th>项目</th><th><a href="#library">Library</a></th><th><a href="#lite">Lite</a></th><th><a href="#scale">Scale</a></th><th><a href="#batch">Batch</a></th><th><a href="#enterprise">Enterprise</a></th></tr>
</thead>
<tbody>
<tr class="qaechi-matrix__group"><th colspan="6">概览</th></tr>
<tr><th>适用场景</th><td>单个 Python 应用</td><td>团队业务、PoC、<br>内部工具</td><td>多系统对接、<br>持续大批量处理</td><td>大批量处理、<br>夜间导入</td><td>核心业务流程</td></tr>
<tr><th>处理规模</th><td>按需逐份处理</td><td>每天数千份</td><td>每天数万份以上</td><td>每次数十万份</td><td>不限</td></tr>
<tr><th>组成部分</th><td>无（库）</td><td>1 个解析服务、<br>监控仪表盘</td><td>API、worker、Kafka、<br>数据库、Redis、sink</td><td>协调器、worker、<br>Kafka、存储</td><td>Scale 配置 + outbox、<br>CDC、Kubernetes</td></tr>
<tr><th>服务器配置</th><td>现有应用服务器</td><td>1 台小型服务器</td><td>1 台大型服务器，<br>或按角色拆分多台</td><td>多台<br>（仅运行期间）</td><td>客户自有平台</td></tr>
<tr class="qaechi-matrix__group"><th colspan="6">最低配置 <span class="qaechi-matrix__note">（括号内为推荐值）</span></th></tr>
<tr><th>操作系统</th><td>Linux、macOS、Windows</td><td>64 位 Linux<br>（x86_64、arm64）<br>Ubuntu 22.04+、<br>Debian 12+、Rocky 9+</td><td>与 Lite 相同</td><td>与 Scale 相同</td><td>与 Scale 相同</td></tr>
<tr><th>Python</th><td>3.11 及以上<br>（已验证 3.11 至 3.13）</td><td>不需要<br>（镜像内置 3.13）</td><td>不需要</td><td>不需要</td><td>不需要</td></tr>
<tr><th>容器</th><td>不需要</td><td>Docker Engine 27+、<br>Compose v2</td><td>单机：Compose v2<br>生产：Kubernetes 1.30+</td><td>Docker 或<br>Kubernetes 1.30+</td><td>Kubernetes 1.30+</td></tr>
<tr><th>CPU</th><td>1 vCPU (2)</td><td>2 vCPU (4)</td><td>单机：4 vCPU (8)<br>生产：<a href="#scale-placement">按组件</a></td><td>按组件</td><td>按组件</td></tr>
<tr><th>内存</th><td>1 GB (2)</td><td>4 GB (8)</td><td>单机：8 GB (16)<br>生产：按组件</td><td>按组件</td><td>按组件</td></tr>
<tr><th>磁盘</th><td>可用空间 1 GB</td><td>SSD 20 GB (50)</td><td>单机：SSD 50 GB (100)<br>生产：按组件</td><td>SSD、对象存储</td><td>SSD、持久卷</td></tr>
<tr><th>网络</th><td>LLM 端点<br>（可选）</td><td>+ 构建时访问<br>PyPI、Docker Hub</td><td>与 Lite 相同，<br>托管 Kafka 和数据库</td><td>与 Scale 相同</td><td>支持内网隔离部署<br>（镜像仓库镜像）</td></tr>
</tbody>
</table>
</div>

以上为参考起点。大型 PDF 每个 worker 需要更多内存，请用实际文档运行
[qaechi-stack](https://github.com/qaechi/qaechi-stack) 中的 `scripts/loadtest.py` 进行容量评估。
端口、安全和按组件的生产规格：[部署与服务器配置](deploy.md)。

## 各技术栈所需模块与部署位置 { #modules-by-stack }

每个单元格表示该模块**部署在哪台服务器上**。`-` 表示该技术栈不使用此模块。

<div class="qaechi-matrix" markdown="0">
<table>
<thead>
<tr><th>模块</th><th>Library</th><th>Lite</th><th>Scale</th><th>Batch</th><th>Enterprise</th></tr>
</thead>
<tbody>
<tr><th>qaechi-parser 库<span class="qaechi-matrix__kind">库</span></th><td>应用服务器<br>（进程内）</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
<tr><th>parser API<span class="qaechi-matrix__kind">服务</span></th><td>-</td><td>解析服务器</td><td>2 台以上 API 服务器<br>（负载均衡之后）</td><td>API 服务器</td><td>Kubernetes Pod</td></tr>
<tr><th>parser worker<span class="qaechi-matrix__kind">服务</span></th><td>-</td><td>内置于 API<br>（后台处理）</td><td>N 台 worker 节点</td><td>worker 节点<br>（运行期间扩容）</td><td>Kubernetes Pod<br>（KEDA 自动扩缩）</td></tr>
<tr><th>qaechi-sink<span class="qaechi-matrix__kind">服务</span></th><td>-</td><td>-</td><td>靠近数据库的服务器</td><td>靠近数据库的服务器</td><td>Kubernetes Pod</td></tr>
<tr><th>qaechi-contracts<span class="qaechi-matrix__kind">库</span></th><td>-</td><td>可选<br>（调用方应用）</td><td>发布作业的服务</td><td>发布作业的服务</td><td>业务服务</td></tr>
<tr><th>Kafka<span class="qaechi-matrix__kind">基础设施</span></th><td>-</td><td>-</td><td>3 台消息服务器<br>或托管服务（MSK）</td><td>与 Scale 共用</td><td>托管 Kafka</td></tr>
<tr><th>作业存储数据库<span class="qaechi-matrix__kind">基础设施</span></th><td>-</td><td>可选：解析服务器<br>或托管数据库</td><td>数据库服务器<br>（主 1 台 + 备 1 台）</td><td>与 Scale 共用</td><td>托管数据库</td></tr>
<tr><th>Redis<span class="qaechi-matrix__kind">基础设施：结果缓存、<br>共享调用限额</span></th><td>-</td><td>-</td><td>1 台 Redis 服务器<br>或托管服务（ElastiCache）</td><td>与 Scale 共用</td><td>托管 Redis</td></tr>
<tr><th>可观测性<span class="qaechi-matrix__kind">基础设施：VictoriaMetrics、<br>Tempo、Grafana</span></th><td>-</td><td>解析服务器</td><td>监控服务器</td><td>监控服务器</td><td>ELK 或<br>客户自有监控平台</td></tr>
<tr><th>batch coordinator<span class="qaechi-matrix__kind">服务</span></th><td>-</td><td>-</td><td>API 旁<br>（可选）</td><td>1 个常驻服务</td><td>-</td></tr>
<tr><th>对象存储<span class="qaechi-matrix__kind">基础设施：S3、<br>SeaweedFS（<code>lake</code>）</span></th><td>-</td><td>可选<br>（源文档）</td><td>可选：源文档、<br>Parquet 结果</td><td>源文档、清单、<br>报告、Parquet</td><td>你的对象存储</td></tr>
<tr><th>outbox、CDC relay<span class="qaechi-matrix__kind">库与服务</span></th><td>-</td><td>-</td><td>-</td><td>-</td><td>业务服务服务器、<br>CDC 服务器</td></tr>
</tbody>
</table>
</div>

各模块的安装命令与扩展方式：[模块组成](modules.md)。

## 各技术栈详情 { #stack-details }

=== "Library"

    <span id="library"></span>

    **推荐场景：** 单个 Python 应用自行解析文档并同步获取结果。

    <div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

    ```mermaid
    flowchart LR
      app["业务应用<br/>（Python）"] -- "parse_file(path)" --> lib["qaechi-parser<br/>（同一进程）"]
      lib --> res["附带引用和页码的值"]
      res --> app
    ```

    </div>

    1. 使用 `pip install "qaechi-parser[parse]"` 安装；需要 LLM 抽取时加上 `llm`。
    2. 调用 `qaechi.parser.parse_file(path, doc_type)`，返回 `Extraction`。
    3. 将结果写入业务系统的存储。

    <span id="library-placement"></span>**服务器部署**

    | 服务器 | 部署模块 | 说明 |
    |---|---|---|
    | 现有应用服务器 | 业务应用 + `qaechi-parser[parse]` | 无需额外服务器，在应用资源内运行 |
    | LLM 端点（可选） | 云端或内部 LLM | 仅在使用 LLM 时需要 |

    如果需要被其他语言的服务调用，或需要通过仪表盘管理处理量与质量，请升级到 Lite。

=== "Lite"

    <span id="lite"></span>

    **推荐场景：** 多个应用或小团队通过 HTTP 提交文档，并需要监控处理状况。

    <div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

    ```mermaid
    flowchart LR
      subgraph yours["业务系统"]
        app["业务应用<br/>（任意语言）"]
      end
      subgraph lite["Lite 技术栈（1 台服务器）"]
        api["qaechi-parser<br/>HTTP 服务"]
        obs["指标、trace、<br/>Grafana 仪表盘"]
      end
      app -- "1. POST /jobs" --> api
      api -- "2. 立即返回 jobId" --> app
      app -- "3. GET /jobs/{id}, /results/{id}" --> api
      api -. "指标和 trace" .-> obs
    ```

    </div>

    1. 应用提交作业后立即获得作业 ID，解析在后台进行。
    2. 查询作业状态后获取结果，每个值都附带引用和页码。
    3. 在仪表盘上监控每分钟处理量、p95 延迟以及已核验依据的比例。

    <span id="lite-placement"></span>**服务器部署**

    | 服务器 | 部署模块 | 规格 |
    |---|---|---|
    | 解析服务器（1 台） | parser API（`qaechi-parser serve`）、VictoriaMetrics、Tempo、Grafana | 2 vCPU、4 GB、SSD 20 GB（推荐 4 vCPU、8 GB） |
    | 数据库（可选） | PostgreSQL、MySQL、MongoDB 之一 | 与解析服务器同机，或使用托管数据库 |
    | 业务应用服务器 | 现有应用（仅 HTTP 调用） | 无需额外安装 |

    **部署方式：** 按[快速开始](start.md)操作即可。[qaechi-stack](https://github.com/qaechi/qaechi-stack) 中的 `stacks/lite`。结果默认保存在内存中；
    设置 `QAECHI_DATABASE_URL` 后会持久化到 PostgreSQL、MySQL 或 MongoDB。

=== "Scale"

    <span id="scale"></span>

    **推荐场景：** 文档全天从多个系统持续流入，单个进程无法跟上；或者结果需要不经轮询直接写入业务数据库。

    <div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

    ```mermaid
    flowchart TB
      subgraph intake["① 作业受理"]
        direction LR
        app["业务应用"] -- "POST /jobs" --> api["parser API"] -- "发布" --> jobs[("Kafka<br/>作业主题")]
      end
      subgraph proc["② 并行处理与结果写入"]
        direction LR
        w["parser worker × N"] -- "结果事件" --> results[("Kafka<br/>结果主题")] --> sink["qaechi-sink"] -- "值与依据" --> db[("业务数据库<br/>PostgreSQL (pgvector)、Supabase、<br/>MySQL、MongoDB、webhook、<br/>S3 中的 Parquet")]
      end
      intake --> proc
    ```

    </div>

    1. 应用以与 Lite 相同的方式提交作业。API 保存作业并发布到 Kafka。
    2. worker 进程并行解析，通过副本数调整处理能力。
    3. 每个作业完成后发布结果事件，其他服务也可以订阅。
    4. **qaechi-sink** 将值、页码和引用写入业务数据库、调用 webhook，或以 Parquet 文件写入 S3。启用 `vectors` 后，
       还会为每个已核实的值把依据向量存入 pgvector，让检索结果可以引用出处。
    5. 应用在原本读取数据的位置读取结果。

    重复投递的消息会被跳过，处理中断的作业按设定次数重试，无法处理的消息进入 dead-letter 主题。
    详见：[系统架构](how-it-works.md#scale)。

    ??? info "服务器部署（生产环境）"

        <span id="scale-placement"></span>

        | 服务器角色 | 部署模块 | 单实例规格 | 数量 |
        |---|---|---|---|
        | API 服务器 | parser API | 1 vCPU、1 GB | 2 台以上，位于负载均衡之后 |
        | worker 节点 | parser worker（`qaechi-parser worker`） | 每进程 1 vCPU、1 至 2 GB | 按需，不超过作业主题的分区数 |
        | 消息服务器 | Kafka 4.4（KRaft） | 2 vCPU、8 GB、SSD 100 GB | 3 台，或托管服务（Amazon MSK） |
        | 数据库服务器 | PostgreSQL、MySQL、MongoDB（作业存储与写入目标） | 2 vCPU、8 GB、SSD 50 GB | 主 1 台 + 备 1 台，或托管服务 |
        | 缓存服务器 | Redis 7+ 或兼容服务（结果缓存与共享 LLM 调用限额） | 1 vCPU、2 GB | 1 台，或托管服务（Amazon ElastiCache） |
        | 写入服务器 | qaechi-sink（与数据库同一网络） | 0.5 vCPU、512 MB | 1 至 2 台 |
        | 监控服务器 | VictoriaMetrics、Tempo、Grafana | 2 vCPU、4 GB、SSD 50 GB | 1 台 |

    PoC 或中等规模时，以上全部可以用一个 Compose 文件运行在 1 台服务器上（4 vCPU、8 GB、SSD 50 GB 以上）。

    **部署方式：** [qaechi-stack](https://github.com/qaechi/qaechi-stack) 中的 `stacks/scale`。生产环境建议使用托管
    Kafka（例如 Amazon MSK）、托管数据库和托管 Redis（例如 Amazon ElastiCache）。

=== "Batch"

    <span id="batch"></span>

    **推荐场景：** 一次性或每晚导入大量文档，例如构建 RAG 索引。

    <div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

    ```mermaid
    flowchart LR
      t["CLI、POST /runs<br/>或 Airflow"] --> c
      m["清单或文件夹<br/>（10 万个文件，s3:// 或 dir:）"] --> c["batch coordinator"]
      c -- "控制节奏、重试" --> jobs[("Kafka 作业")]
      jobs --> w["worker × N<br/>（运行期间扩容）"]
      w --> results[("结果")]
      results --> c
      results --> sink["sink"] --> out[("Parquet、pgvector、<br/>业务数据库")]
      c --> rep["进度、Grafana<br/>与最终报告"]
    ```

    </div>

    在 Scale 的 worker 和 sink 基础上，增加一个负责拆分清单、跟踪进度并生成报告（JSON、CSV、HTML）的协调器。协调器是一个通过 HTTP API 接收运行的常驻服务
    （`qaechi-batch serve`，PyPI 0.2.0 起提供），已包含在 [qaechi-stack](https://github.com/qaechi/qaechi-stack) 的 `stacks/scale` 中。Batch 部署即
    Scale 部署加上协调器，并在运行期间增加 worker。

    一次运行的流程：

    1. **提交**清单：文档列表（JSONL、CSV）或文件夹（`s3://bucket/prefix/`、`dir:/path/`），并附上
       run spec：默认 `docType` 和字段、按文件模式的规则、重试、同时进入队列的文档数，以及
       `failThreshold`。开启 `incremental` 后，之前运行中已解析的文件会被跳过。
    2. 协调器按 worker 能跟上的速度把文档**发布**到 jobs 主题，并按错误码**重试**失败的文档（超时或
       调用限流会重试，不存在或无法读取的文件不重试）。
    3. 用 `qaechi-batch status <runId>` 查看进度、速率和剩余时间，可以暂停、恢复或取消，并用
       `retry-failed` 只重新发送失败的文档。Grafana 的 **Qaechi: batch runs** 仪表盘展示每次运行的流量、
       质量和导入情况。
    4. 运行以 `succeeded` 结束；若最终失败文档的比例超过 `failThreshold`，则以
       `completed_with_failures` 结束。**报告**（JSON、CSV、HTML）列出每个失败及其错误码。

    可以通过 CLI、HTTP（`POST /runs`）或 Python 的 `BatchClient`（`pip install qaechi-batch`，仅客户端）
    启动运行。定时运行可参考 [Airflow 示例](https://github.com/qaechi/qaechi-examples/tree/main/batch/airflow)，其中包含 deferrable operator 以及夜间和
    backfill DAG。开启 qaechi-stack 的 `lake` profile 后会增加 SeaweedFS 对象存储：源文档、清单和报告
    放在 `s3://`，所有结果以 Parquet 保存。

    ??? info "服务器部署"

        <span id="batch-placement"></span>

        | 服务器角色 | 部署模块 | 说明 |
        |---|---|---|
        | 协调器 | batch coordinator（`qaechi-batch serve`） | 1 个常驻服务。状态保存在数据库中，重启后可继续未完成的运行 |
        | worker 节点 | parser worker | 仅在运行期间扩容，结束后缩容 |
        | 消息、数据库、写入 | Kafka、数据库、qaechi-sink | 可与 Scale 部署共用 |
        | 存储 | S3 或 S3 兼容对象存储（qaechi-stack 使用 SeaweedFS）、Parquet、带 pgvector 的 PostgreSQL | 保存源文档、清单、报告和导入结果 |

=== "Enterprise"

    <span id="enterprise"></span>

    **推荐场景：** 解析请求是业务事务（订单、理赔、合同）的一部分，不允许丢失；或数据不能离开内部网络。

    <div class="qaechi-diagram" data-hint="左右滚动查看完整图示" markdown>

    ```mermaid
    flowchart TB
      subgraph svc["① 业务事务（单次提交）"]
        direction LR
        biz["业务数据<br/>（订单、理赔）"] ~~~ out["outbox 记录<br/>（解析请求）"]
      end
      subgraph relay["② 请求转发"]
        direction LR
        cdc["CDC relay<br/>（Eventuate、Debezium）"] --> jobs[("Kafka<br/>作业主题")]
      end
      subgraph proc["③ 处理与写入"]
        direction LR
        w["parser worker × N"] --> results[("结果主题")] --> sink["qaechi-sink"] --> back[("业务数据库")]
      end
      svc --> relay --> proc
    ```

    </div>

    业务数据变更与解析请求在同一事务中提交，由 CDC 发布请求。没有双写，请求就不会丢失。再加上内部 LLM、
    按队列积压自动扩缩的 Kubernetes 以及 ELK。[联系我们](enterprise.md)

    ??? info "服务器部署"

        <span id="enterprise-placement"></span>

        | 服务器角色 | 部署模块 | 说明 |
        |---|---|---|
        | 业务服务服务器 | 业务应用 + qaechi-outbox | outbox 表与业务数据库处于同一事务 |
        | CDC 服务器 | Eventuate 或 Debezium | 将业务数据库的 outbox 转发到 Kafka |
        | Kubernetes 集群 | parser API、parser worker（KEDA）、qaechi-sink | Helm Chart |
        | 消息、数据库 | 托管 Kafka、托管数据库 | 位于客户的云或数据中心 |
        | 推理服务器 | 内部 LLM（GPU 或 CPU） | 无外部调用 |
        | 监控 | ELK 或客户自有监控平台 | 通过 OpenTelemetry 对接 |
