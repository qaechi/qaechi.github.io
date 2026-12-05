---
title: Choosing a stack
description: How to choose a qaechi stack for your volume and environment, with minimum requirements, the modules each stack needs and which server each one runs on, and when to talk to us about enterprise use.
---

# Choosing a stack

<p class="qaechi-motto">Every stack speaks the same API. Your code stays the same; <mark>only the scale changes</mark>.</p>

Start with the smallest stack that meets today's needs. Every stack uses the same API and the same messages
([qaechi-contracts](modules.md#contracts)), so your application code does not change when you move up.

## Comparison and minimum requirements { #requirements }

<div class="qaechi-matrix" markdown="0">
<table>
<thead>
<tr><th></th><th><a href="#library">Library</a></th><th><a href="#lite">Lite</a></th><th><a href="#scale">Scale</a></th><th><a href="#batch">Batch</a></th><th><a href="#enterprise">Enterprise</a></th></tr>
</thead>
<tbody>
<tr class="qaechi-matrix__group"><th colspan="6">Overview</th></tr>
<tr><th>Best for</th><td>One Python<br>application</td><td>A team, a PoC,<br>internal tools</td><td>Many systems,<br>steady high volume</td><td>Bulk or<br>nightly loads</td><td>Core business<br>processes</td></tr>
<tr><th>Volume</th><td>Per request</td><td>Up to thousands a day</td><td>Tens of thousands<br>a day and more</td><td>Hundreds of thousands<br>per run</td><td>Unlimited</td></tr>
<tr><th>Components</th><td>None (a library)</td><td>1 parser service,<br>dashboards</td><td>API, workers, Kafka,<br>database, Redis, sink</td><td>Coordinator, workers,<br>Kafka, storage</td><td>Scale + outbox,<br>CDC, Kubernetes</td></tr>
<tr><th>Servers</th><td>Your existing<br>app server</td><td>1 small server</td><td>1 large server, or<br>several by role</td><td>Several,<br>for the run only</td><td>Your platform</td></tr>
<tr class="qaechi-matrix__group"><th colspan="6">Minimum requirements <span class="qaechi-matrix__note">(recommended in brackets)</span></th></tr>
<tr><th>OS</th><td>Linux, macOS, Windows</td><td>64-bit Linux<br>(x86_64, arm64)<br>Ubuntu 22.04+,<br>Debian 12+, Rocky 9+</td><td>Same as Lite</td><td>Same as Scale</td><td>Same as Scale</td></tr>
<tr><th>Python</th><td>3.11 or later<br>(tested 3.11 to 3.13)</td><td>Not needed<br>(images ship 3.13)</td><td>Not needed</td><td>Not needed</td><td>Not needed</td></tr>
<tr><th>Containers</th><td>Not needed</td><td>Docker Engine 27+,<br>Compose v2</td><td>One host: Compose v2<br>Production: Kubernetes 1.30+</td><td>Docker or<br>Kubernetes 1.30+</td><td>Kubernetes 1.30+</td></tr>
<tr><th>CPU</th><td>1 vCPU (2)</td><td>2 vCPU (4)</td><td>One host: 4 vCPU (8)<br>Production: <a href="#scale-placement">per component</a></td><td>Per component</td><td>Per component</td></tr>
<tr><th>Memory</th><td>1 GB (2)</td><td>4 GB (8)</td><td>One host: 8 GB (16)<br>Production: per component</td><td>Per component</td><td>Per component</td></tr>
<tr><th>Disk</th><td>1 GB free</td><td>20 GB SSD (50)</td><td>One host: 50 GB SSD (100)<br>Production: per component</td><td>SSD, object storage</td><td>SSD, persistent volumes</td></tr>
<tr><th>Network</th><td>LLM endpoint<br>(optional)</td><td>+ PyPI, Docker Hub<br>while building</td><td>Same as Lite, plus<br>managed Kafka and DB</td><td>Same as Scale</td><td>Air-gapped possible<br>(image mirror)</td></tr>
</tbody>
</table>
</div>

These are starting points. Large PDFs need more memory per worker; size your deployment by
running `scripts/loadtest.py` from [qaechi-stack](https://github.com/qaechi/qaechi-stack) on your own documents.
Ports, security and per-component production sizes: [Deployment](deploy.md).

## Modules per stack and where they run { #modules-by-stack }

Each cell names **the server the module is installed on**. A dash means the stack does not use that module.

<div class="qaechi-matrix" markdown="0">
<table>
<thead>
<tr><th>Module</th><th>Library</th><th>Lite</th><th>Scale</th><th>Batch</th><th>Enterprise</th></tr>
</thead>
<tbody>
<tr><th>qaechi-parser library<span class="qaechi-matrix__kind">Library</span></th><td>App server<br>(in process)</td><td>-</td><td>-</td><td>-</td><td>-</td></tr>
<tr><th>parser API<span class="qaechi-matrix__kind">Server</span></th><td>-</td><td>Parser server</td><td>2+ API servers<br>(behind a load balancer)</td><td>API server</td><td>Kubernetes pods</td></tr>
<tr><th>parser worker<span class="qaechi-matrix__kind">Server</span></th><td>-</td><td>Built into the API<br>(background)</td><td>N worker nodes</td><td>Worker nodes<br>(scaled for the run)</td><td>Kubernetes pods<br>(KEDA autoscaling)</td></tr>
<tr><th>qaechi-sink<span class="qaechi-matrix__kind">Server</span></th><td>-</td><td>-</td><td>Next to your database</td><td>Next to your database</td><td>Kubernetes pods</td></tr>
<tr><th>qaechi-contracts<span class="qaechi-matrix__kind">Library</span></th><td>-</td><td>Optional<br>(calling apps)</td><td>Services that<br>publish jobs</td><td>Services that<br>publish jobs</td><td>Business services</td></tr>
<tr><th>Kafka<span class="qaechi-matrix__kind">Infrastructure</span></th><td>-</td><td>-</td><td>3 messaging servers<br>or managed (MSK)</td><td>Shared with Scale</td><td>Managed Kafka</td></tr>
<tr><th>Job store database<span class="qaechi-matrix__kind">Infrastructure</span></th><td>-</td><td>Optional: parser server<br>or a managed DB</td><td>Database server<br>(primary + standby)</td><td>Shared with Scale</td><td>Managed database</td></tr>
<tr><th>Redis<span class="qaechi-matrix__kind">Infrastructure: result cache,<br>shared rate limit</span></th><td>-</td><td>-</td><td>1 Redis server<br>or managed (ElastiCache)</td><td>Shared with Scale</td><td>Managed Redis</td></tr>
<tr><th>Observability<span class="qaechi-matrix__kind">Infrastructure: VictoriaMetrics,<br>Tempo, Grafana</span></th><td>-</td><td>Parser server</td><td>Monitoring server</td><td>Monitoring server</td><td>ELK or your<br>observability platform</td></tr>
<tr><th>batch coordinator<span class="qaechi-matrix__kind">Server</span></th><td>-</td><td>-</td><td>Next to the API<br>(optional)</td><td>1 long-running<br>service</td><td>-</td></tr>
<tr><th>Object storage<span class="qaechi-matrix__kind">Infrastructure: S3,<br>SeaweedFS (<code>lake</code>)</span></th><td>-</td><td>Optional<br>(sources)</td><td>Optional: sources,<br>Parquet results</td><td>Sources, manifests,<br>reports, Parquet</td><td>Your object storage</td></tr>
<tr><th>outbox, CDC relay<span class="qaechi-matrix__kind">Library and server</span></th><td>-</td><td>-</td><td>-</td><td>-</td><td>Business service servers,<br>CDC server</td></tr>
</tbody>
</table>
</div>

Install commands and how each module scales: [Modules](modules.md).

## Each stack in detail { #stack-details }

=== "Library"

    <span id="library"></span>

    **Best for:** one Python application that parses documents itself and waits for the result.

    <div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

    ```mermaid
    flowchart LR
      app["Your application<br/>(Python)"] -- "parse_file(path)" --> lib["qaechi-parser<br/>(same process)"]
      lib --> res["Values with<br/>quote and page"]
      res --> app
    ```

    </div>

    1. Install with `pip install "qaechi-parser[parse]"`; add `llm` for LLM extraction.
    2. Call `qaechi.parser.parse_file(path, doc_type)` and get an `Extraction` back.
    3. Store the result wherever your system keeps its data.

    <span id="library-placement"></span>**Server layout**

    | Server | Installed | Notes |
    |---|---|---|
    | Your existing application server | Your application + `qaechi-parser[parse]` | No extra server; runs within your application's resources |
    | LLM endpoint (optional) | A cloud or in-house LLM | Only if you use one |

    Move to Lite when services in other languages need to call it, or when you want throughput and quality on a dashboard.

=== "Lite"

    <span id="lite"></span>

    **Best for:** several applications or a small team sending documents over HTTP, with visibility into processing.

    <div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

    ```mermaid
    flowchart LR
      subgraph yours["Your systems"]
        app["Your application<br/>(any language)"]
      end
      subgraph lite["Lite stack (one server)"]
        api["qaechi-parser<br/>HTTP service"]
        obs["Metrics, traces,<br/>Grafana dashboard"]
      end
      app -- "1. POST /jobs" --> api
      api -- "2. jobId right away" --> app
      app -- "3. GET /jobs/{id}, /results/{id}" --> api
      api -. "metrics and traces" .-> obs
    ```

    </div>

    1. Your application submits a job and gets a job ID right away; parsing runs in the background.
    2. It checks the job status, then reads the result: every value with its quote and page.
    3. The dashboard shows jobs per minute, p95 latency and the share of values with verified evidence.

    <span id="lite-placement"></span>**Server layout**

    | Server | Installed | Size |
    |---|---|---|
    | Parser server (1) | parser API (`qaechi-parser serve`), VictoriaMetrics, Tempo, Grafana | 2 vCPU, 4 GB, 20 GB SSD (recommended 4 vCPU, 8 GB) |
    | Database (optional) | PostgreSQL, MySQL or MongoDB | On the parser server or a managed database |
    | Application servers | Your applications (HTTP calls only) | Nothing to install |

    **Set up:** follow the [quick start](start.md). `stacks/lite` in [qaechi-stack](https://github.com/qaechi/qaechi-stack). Results are kept in memory
    by default; set `QAECHI_DATABASE_URL` to persist them in PostgreSQL, MySQL or MongoDB.

=== "Scale"

    <span id="scale"></span>

    **Best for:** documents arriving all day from several systems, more than one process can handle, or results
    that must land in your operational database without polling.

    <div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

    ```mermaid
    flowchart TB
      subgraph intake["① Intake"]
        direction LR
        app["Your application"] -- "POST /jobs" --> api["parser API"] -- "publish" --> jobs[("Kafka<br/>jobs topic")]
      end
      subgraph proc["② Parallel processing and delivery"]
        direction LR
        w["parser workers × N"] -- "result event" --> results[("Kafka<br/>results topic")] --> sink["qaechi-sink"] -- "values and evidence" --> db[("Your database<br/>PostgreSQL (pgvector), Supabase,<br/>MySQL, MongoDB, webhook,<br/>Parquet in S3")]
      end
      intake --> proc
    ```

    </div>

    1. Your application submits jobs exactly as with Lite. The API stores each job and publishes it to Kafka.
    2. Worker processes parse in parallel; throughput scales with the number of replicas.
    3. Each finished job produces a result event that any service can subscribe to.
    4. **qaechi-sink** writes values, pages and quotes into your database, calls your webhook, or writes
       Parquet files to S3. With `vectors` it also stores one evidence vector per verified value in
       pgvector, for search that cites its source.
    5. Your application reads the results where it already reads its data.

    Redelivered messages are skipped, interrupted jobs are retried a bounded number of times, and unreadable
    messages go to a dead-letter topic. Details: [Architecture](how-it-works.md#scale).

    ??? info "Server layout (production)"

        <span id="scale-placement"></span>

        | Server role | Installed | Per instance | Count |
        |---|---|---|---|
        | API servers | parser API | 1 vCPU, 1 GB | 2 or more, behind a load balancer |
        | Worker nodes | parser worker (`qaechi-parser worker`) | 1 vCPU, 1 to 2 GB per process | As needed, up to the jobs topic's partitions |
        | Messaging servers | Kafka 4.4 (KRaft) | 2 vCPU, 8 GB, 100 GB SSD | 3, or managed (Amazon MSK) |
        | Database servers | PostgreSQL, MySQL or MongoDB (job store and sink target) | 2 vCPU, 8 GB, 50 GB SSD | Primary + standby, or managed |
        | Cache server | Redis 7+ or compatible (result cache and shared LLM rate limit) | 1 vCPU, 2 GB | 1, or managed (Amazon ElastiCache) |
        | Sink server | qaechi-sink (same network as the database) | 0.5 vCPU, 512 MB | 1 to 2 |
        | Monitoring server | VictoriaMetrics, Tempo, Grafana | 2 vCPU, 4 GB, 50 GB SSD | 1 |

    For a PoC or medium volume, all of the above runs from one Compose file on a single server (4 vCPU, 8 GB, 50 GB SSD or more).

    **Set up:** `stacks/scale` in [qaechi-stack](https://github.com/qaechi/qaechi-stack). In production, use a
    managed Kafka (for example Amazon MSK), a managed database and a managed Redis (for example Amazon ElastiCache).

=== "Batch"

    <span id="batch"></span>

    **Best for:** loading a large archive once, or every night, for example to build a RAG index.

    <div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

    ```mermaid
    flowchart LR
      t["CLI, POST /runs<br/>or Airflow"] --> c
      m["Manifest or folder<br/>(100k files, s3:// or dir:)"] --> c["batch coordinator"]
      c -- "paced, retried" --> jobs[("Kafka jobs")]
      jobs --> w["workers × N<br/>(scaled for the run)"]
      w --> results[("results")]
      results --> c
      results --> sink["sink"] --> out[("Parquet, pgvector,<br/>your database")]
      c --> rep["Progress, Grafana<br/>and final report"]
    ```

    </div>

    The same workers and sink as Scale, plus a coordinator that splits the manifest, tracks progress and writes
    a report (JSON, CSV, HTML). The coordinator is one long-running service (`qaechi-batch serve`, on PyPI
    from 0.2.0) that takes runs over an HTTP API. `stacks/scale` in [qaechi-stack](https://github.com/qaechi/qaechi-stack) includes it, so a Batch
    deployment is a Scale deployment plus the coordinator, with more workers while a run is going.

    How a run works:

    1. **Submit** a manifest: a JSONL or CSV list of documents, or a folder (`s3://bucket/prefix/` or
       `dir:/path/`), with a run spec: default `docType` and fields, rules per file pattern, retries,
       how many documents are in the queue at once, and a `failThreshold`. With `incremental`, files
       already parsed in an earlier run are skipped.
    2. The coordinator **publishes** the documents to the jobs topic at the pace the workers keep up
       with, and **retries** failures by error code (a timeout or a rate limit is retried, a missing or
       unreadable file is not).
    3. Follow it with `qaechi-batch status <runId>` (progress, rate, time left), pause, resume or
       cancel it, and send failed documents again with `retry-failed`. The **Qaechi: batch runs**
       dashboard in Grafana shows every run's flow, quality and loading.
    4. At the end the run is `succeeded`, or `completed_with_failures` when more than `failThreshold`
       of the documents failed for good. Its **report** (JSON, CSV, HTML) lists every failure with its
       error code.

    Start runs from the CLI, over HTTP (`POST /runs`), or from Python with `BatchClient`
    (`pip install qaechi-batch`, the client only). For schedules, the
    [Airflow sample](https://github.com/qaechi/qaechi-examples/tree/main/batch/airflow) has a deferrable operator and nightly and backfill DAGs.
    With the `lake` profile, qaechi-stack adds a SeaweedFS object store: sources, manifests and
    reports in `s3://`, and every result as Parquet.

    ??? info "Server layout"

        <span id="batch-placement"></span>

        | Server role | Installed | Notes |
        |---|---|---|
        | Coordinator | batch coordinator (`qaechi-batch serve`) | One long-running service; its state is in the database, so a restart picks up where a run left off |
        | Worker nodes | parser worker | Scaled out for the run, then back down |
        | Messaging, database, sink | Kafka, database, qaechi-sink | Can be shared with a Scale deployment |
        | Storage | S3 or S3-compatible object storage (SeaweedFS in qaechi-stack), Parquet, PostgreSQL with pgvector | Source documents, manifests, reports and loaded results |

=== "Enterprise"

    <span id="enterprise"></span>

    **Best for:** parse requests that are part of a business transaction (an order, a claim, a contract) and
    must never be lost, or data that may not leave your network.

    <div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

    ```mermaid
    flowchart TB
      subgraph svc["① Business transaction (one commit)"]
        direction LR
        biz["Business data<br/>(order, claim)"] ~~~ out["Outbox record<br/>(parse request)"]
      end
      subgraph relay["② Request relay"]
        direction LR
        cdc["CDC relay<br/>(Eventuate, Debezium)"] --> jobs[("Kafka<br/>jobs topic")]
      end
      subgraph proc["③ Processing and delivery"]
        direction LR
        w["parser workers × N"] --> results[("results topic")] --> sink["qaechi-sink"] --> back[("Your database")]
      end
      svc --> relay --> proc
    ```

    </div>

    The business change and the parse request commit in one transaction, and change data capture publishes the
    request. No dual write, so no lost request. Add an in-house LLM, Kubernetes that scales on queue lag, and ELK.
    [Contact us](enterprise.md)

    ??? info "Server layout"

        <span id="enterprise-placement"></span>

        | Server role | Installed | Notes |
        |---|---|---|
        | Business service servers | Your application + qaechi-outbox | The outbox table shares the business database transaction |
        | CDC server | Eventuate or Debezium | Relays the outbox to Kafka |
        | Kubernetes cluster | parser API, parser workers (KEDA), qaechi-sink | Helm chart |
        | Messaging, database | Managed Kafka, managed database | In your cloud or data center |
        | Inference servers | In-house LLM (GPU or CPU) | No external calls |
        | Monitoring | ELK or your observability platform | Connected over OpenTelemetry |
