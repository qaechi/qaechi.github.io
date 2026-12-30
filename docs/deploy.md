---
title: Deployment
description: How to prepare servers for qaechi, where each module runs, minimum and recommended sizes per stack, and which databases are supported.
---

# Deployment

<p class="qaechi-motto">Pin a release tag, keep secrets out of Git, and <mark>keep the API off the internet</mark>.</p>

## Prepare the servers

| | Requirement |
|---|---|
| **OS** | 64-bit Linux, x86_64 or arm64: Ubuntu 24.04 LTS, Debian 13, RHEL or Rocky 9 and similar. macOS and Windows (WSL 2) for development |
| **Containers** | Docker Engine 27+ with Compose v2 for a single host; Kubernetes 1.30+ for clusters |
| **Python** | 3.11 to 3.13, only if you install the packages directly instead of using the images |
| **Outbound network** | PyPI and Docker Hub while building; your LLM endpoint if you use a paid one; the Ollama model library once, to download a local model. Nothing else |
| **Storage** | SSD. Kafka and the databases need persistent volumes |
| **Time** | NTP on every host (traces and Kafka timestamps) |

Ports, all on the internal network unless you publish them:

| Port | Service | Publish to |
|---|---|---|
| 3100 | parser API | Your apps only (loopback or private network). Never the internet |
| 3000 | Grafana | Operators |
| 9092 | Kafka | Internal only |
| 5432, 3306, 27017 | PostgreSQL, MySQL, MongoDB | Internal only |
| 6379 | Redis | Internal only |
| 4318, 8428, 3200 | OTLP, VictoriaMetrics, Tempo | Internal only |
| 3200 (host) | batch coordinator API | Operators and schedulers such as Airflow; loopback or private network. In qaechi-stack, Tempo's 3200 stays inside the stack network |
| 8333 | S3 API of the object store (SeaweedFS, `lake` profile) | Internal only |

## Where each module runs

| Module | Kind | Install with | Typical placement |
|---|---|---|---|
| qaechi-parser (library) | Library | `pip install qaechi-parser` | Inside your Python app |
| parser API | Server | Image from qaechi-stack, or `pip install "qaechi-parser[server,...]"` | App network, behind your gateway |
| parser worker | Server | Same image, command `qaechi-parser worker` | CPU nodes; scale with replicas |
| qaechi-sink | Server | Image from qaechi-stack, or `pip install "qaechi-sink[kafka,...]"` | Near your database |
| Kafka | Infrastructure | Apache Kafka 4.4 (KRaft) or a managed service such as Amazon MSK | Private subnet |
| Source documents | Infrastructure | A folder, an HTTP object store, or AWS S3 and S3-compatible storage (SeaweedFS, Ceph, Cloudflare R2) with `qaechi-parser[s3]` | Readable by the API and every worker |
| Job store | Infrastructure | PostgreSQL, MySQL or MongoDB, self-hosted or managed | Private subnet |
| Result cache and rate limit | Infrastructure | Redis 7+ or compatible (Valkey, Amazon ElastiCache), shared by the API and every worker | Private subnet |
| Observability | Infrastructure | VictoriaMetrics, Tempo, Grafana (in qaechi-stack) or your own OTLP backend | Ops network |
| batch coordinator | Server | Image from qaechi-stack, or `pip install "qaechi-batch[server,s3,otel]"` | Next to Kafka and the database; one per deployment |
| Object storage | Infrastructure | AWS S3 or S3-compatible storage; qaechi-stack's `lake` profile runs SeaweedFS | Readable by the workers, the coordinator and the sink |

## Server sizes

Starting points; very large PDFs need more memory per worker, and OCR adds about 1 s of CPU for
each scanned page.
Measure your own documents with `scripts/loadtest.py` in qaechi-stack. The `ollama` profile needs
memory for the model on top of these; see [Choosing a model](models.md#step-2).

=== "By stack"

    | Stack | Minimum | Recommended | Notes |
    |---|---|---|---|
    | Library | 1 vCPU, 1 GB RAM | 2 vCPU, 2 GB | Inside your app's own limits |
    | Lite (one host) | 2 vCPU, 4 GB RAM, 20 GB SSD | 4 vCPU, 8 GB, 50 GB | Parser, VictoriaMetrics, Tempo, Grafana |
    | Scale (one host) | 4 vCPU, 8 GB RAM, 50 GB SSD | 8 vCPU, 16 GB, 100 GB | Everything in one Compose project; good for PoC and moderate volume |
    | Scale (production) | see below | | Split across hosts or a cluster |

=== "By component, production"

    | Component | Each instance | How many |
    |---|---|---|
    | parser API | 1 vCPU, 1 GB | 2 or more, behind a load balancer |
    | Worker process | 1 vCPU, 1 to 2 GB | As many as you need, up to the job topic's partitions |
    | qaechi-sink | 0.5 vCPU, 512 MB | 1 or 2 |
    | Kafka broker | 2 vCPU, 8 GB, 100 GB SSD | 3 (or a managed service) |
    | Database | 2 vCPU, 8 GB, 50 GB SSD | 1 primary plus a standby (or a managed service) |
    | Redis | 1 vCPU, 2 GB | 1 (or a managed service) |
    | Observability | 2 vCPU, 4 GB, 50 GB SSD | 1 |

## Databases

Choose with the URL scheme. The same databases work for the parser's job store
(`QAECHI_DATABASE_URL`) and for the sink's target (`QAECHI_SINK_TARGET`).

| Database | URL | Job store | Sink target |
|---|---|---|---|
| PostgreSQL 14+, Amazon RDS and Aurora PostgreSQL, Neon, Cloud SQL | `postgresql://user:pass@host:5432/db` | Yes | Yes |
| Supabase | Connection string from the dashboard, with `?sslmode=require` (direct or pooler) | Yes | Yes |
| MySQL 8.4+, MariaDB 11+, Aurora MySQL | `mysql://user:pass@host:3306/db` (`?ssl=true` for managed) | Yes | Yes |
| MongoDB 7+, MongoDB Atlas, Amazon DocumentDB | `mongodb://...` or `mongodb+srv://...` | Yes | Yes |
| Your application over HTTPS | `https://your-app/hooks/qaechi` (HMAC-signed) | | Yes |
| Anything else | Implement the small `Store` or `Target` interface | Plugin | Plugin |

**Evidence vectors** (qaechi-sink `vectors`) need PostgreSQL with pgvector 0.8 or later and an
OpenAI-compatible embeddings API. The sink stores one vector per verified value, with its quote
and page, so search results can cite their source. qaechi-stack's PostgreSQL image includes
pgvector.

## Run a stack

=== "Lite"

    ```bash
    git clone --branch 2026.12.15 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
    cp .env.example .env        # QAECHI_INTERNAL_TOKEN, GRAFANA_ADMIN_PASSWORD
    docker compose --env-file versions.env --env-file .env -f stacks/lite/docker-compose.yml up -d --build --wait
    scripts/smoke.sh
    ```

    The [quick start](start.md) walks through each line and reads a first document.

=== "Scale"

    ```bash
    git clone --branch 2026.12.15 https://github.com/qaechi/qaechi-stack && cd qaechi-stack
    cp .env.example .env        # set the passwords and the internal token
    docker compose --env-file versions.env --env-file .env -f stacks/scale/docker-compose.yml up -d --build --wait
    scripts/smoke.sh scale
    ```

    Turn on extra parts with `COMPOSE_PROFILES` in `.env`: `lake` adds a SeaweedFS object store and
    writes every result as Parquet to it, `vectors` adds evidence vectors in pgvector (set the
    embeddings API first), `sample-site` adds a small static site on the stack's network to try
    crawling web pages. The batch coordinator is part of the Scale stack; see [Batch](stacks.md#batch).

    To read scanned PDF pages and images, set `QAECHI_PARSER_IMAGE_VARIANT=ocr` in `.env` and start
    again with `--build`: the parser and every worker get Tesseract with Korean and English data
    (about 90 MB more). See [Scanned documents](how-it-works.md#ocr).

### Free local models (Ollama) { #ollama }

Lite and Scale can both run the model inside the stack, so documents stay inside your network and
nothing is billed per token. Add to `.env`:

```bash
COMPOSE_PROFILES=ollama          # with others: COMPOSE_PROFILES=lake,ollama
QAECHI_LLM_PROVIDER=ollama
QAECHI_LLM_MODEL=qwen3.8:27b     # pick by GPU memory, see Choosing a model
```

The first two lines go together: the profile starts Ollama, and `QAECHI_LLM_PROVIDER` points the parser (in
Scale, every worker too) at it. The first start downloads the model into the `ollama-models` volume
before the parser starts (about 18 GB for `qwen3.8:27b`); later starts reuse it.

| Setup | Do this |
|---|---|
| NVIDIA GPU | Add `-f stacks/ollama-gpu.yml` after the stack file. Needs the NVIDIA Container Toolkit on the host |
| CPU only | Nothing more. Practical only for small models such as `gemma4:e4b` |
| Mac, or Ollama already on the host | Docker Desktop on a Mac cannot pass the GPU into a container. Run Ollama on the host, leave the profile off and set `QAECHI_OLLAMA_URL=http://host.docker.internal:11434` |

Check the model with `docker compose ... exec parser qaechi-parser doctor`. `OLLAMA_NUM_PARALLEL`
(default `1`) is how many requests the Ollama server runs at once; every parser process and worker
shares it. Lower `QAECHI_OLLAMA_MAX_CTX` when memory runs out. The **Model calls** row of the
dashboard shows tokens per minute and call time per model. Which model to pick:
[Choosing a model](models.md).

## Versions { #versions }

Each qaechi-stack release is one tested set of exact versions. Check out its tag to start the same
set again later.

| qaechi-stack | qaechi-parser | qaechi-sink | qaechi-batch | qaechi-eval | qaechi-contracts | Schemas | Java modules | qaechi-outbox |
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

Modules talk only through the messages in qaechi-contracts, so within one schema version they work
together across releases. A newer qaechi-batch with an older parser still runs; only the run ID
and error code fields of the results stay empty. When you install the packages yourself, pin a
range such as `qaechi-parser>=2.6,<3`.

The Java modules (`io.github.qaechi`, one version through the BOM) and qaechi-outbox go into
your application, not into the stack. Their columns show the newest release while that stack release is current; any 1.x
works with schema v1, so with every release above. Pin them by range as well:
`qaechi-bom` 1.x, `qaechi-outbox>=1.0,<2`.

JSON Schemas (v1), for publishing jobs or reading results in any language:
[job request](schemas/v1/job-request.schema.json),
[job message](schemas/v1/job-message.schema.json),
[result event](schemas/v1/result-event.schema.json),
[extraction](schemas/v1/extraction.schema.json).

## Security checklist

!!! warning "Check these before you go to production"

    - Keep the parser API off the internet. It trusts callers that hold the internal token; put your
      own authentication in front of it.
    - Store passwords and tokens in a secret manager, not in images or Git.
    - Every image in qaechi-stack is pinned to an exact version and scanned in CI; rebuild when a new
      qaechi-stack release ships security updates.
    - On Supabase, enable Row Level Security on the sink's tables before exposing them through its API.
    - Documents may contain personal data: the parser deletes its temporary copies after each job, and
      logs never contain document text.
    - When the model runs outside your network, set `QAECHI_MASK_FOR_MODEL=external` (the parser's
      `security` extra) so ID numbers do not leave with the text: [Documents from outside](how-it-works.md#untrusted-documents).
