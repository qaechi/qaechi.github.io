---
title: Modules
description: Every qaechi module, whether it is a library or a server, where it runs, and which modules each feature needs.
---

# Modules

qaechi is a set of small modules. **Libraries** go into your application as a dependency.
**Servers** run on your machines as containers or services. Pick only what your features need.

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
flowchart TB
  subgraph app["In your application (libraries)"]
    lib["qaechi-parser<br/>library"]
    con["qaechi-contracts<br/>message schemas"]
    sec["qaechi-security<br/>ID number finder"]
    ev["qaechi-eval<br/>result scoring"]
  end
  subgraph servers["On your servers"]
    api["parser API"]
    w["parser workers"]
    sink["qaechi-sink"]
    bc["batch coordinator"]
  end
  subgraph infra["Infrastructure you run or buy"]
    k[("Kafka")]
    db[("PostgreSQL (pgvector),<br/>MySQL or MongoDB")]
    s3[("Object storage<br/>S3, SeaweedFS")]
    obs["VictoriaMetrics, Tempo,<br/>Grafana"]
  end
  con -. "same messages" .- api
  sec -. "hides ID numbers" .- lib
  ev -. "scores" .- lib
  api --> k --> w
  bc -- "runs" --> k
  web["Web pages<br/>(intranet, notices)"] -- "crawl" --> bc
  bc -- "saved pages" --> s3
  s3 -. "sources" .-> w
  w --> db
  k --> sink --> db
  sink -- "Parquet" --> s3
  api & w & sink & bc -. "metrics, traces" .-> obs
```

</div>

## Libraries and servers { #libraries-and-servers }

=== "Libraries"

    | Module | Install | Gives you |
    |---|---|---|
    | **qaechi-parser** | `pip install "qaechi-parser[parse]"` | Parse files in-process: `parse_file(path, doc_type)` returns values with quote and page |
    | <a id="contracts"></a>**qaechi-contracts** | `pip install qaechi-contracts`, Maven `io.github.qaechi:qaechi-contracts` | Message and API models (Python, Java records) and [JSON Schemas](schemas/v1/job-message.schema.json) for any language. The compatibility line between modules |
    | qaechi-client | Maven `io.github.qaechi:qaechi-client`, Spring Boot starter | Java client for the parser HTTP API: submit a job, wait for it, read the extraction |
    | qaechi-outbox | `pip install qaechi-outbox`, Maven `io.github.qaechi:qaechi-outbox-spring-boot-starter` | Save a business change and its parse request in one transaction |
    | qaechi-batch (client) | `pip install qaechi-batch` | Start and follow batch runs from Python, a script or an Airflow task: `BatchClient` and the `qaechi-batch` CLI. With `[crawl]`, `qaechi-batch crawl` saves web pages and their attachments and writes a manifest |
    | qaechi-security | `pip install qaechi-security` | Finds ID numbers, card numbers and secrets in Korean and English text. Cover them before you store the text, or swap them for marks before a model call and put them back. No dependencies, no network calls; the parser's `security` extra uses it |
    | qaechi-eval | `pip install "qaechi-eval[parse]"` | Scores extraction on your own documents against an answer sheet, and shows which fields changed after you switch the model or prompt. A model judge for single values is experimental: `judge-check` counts how often it is wrong. Runs one command and exits |

    The Java modules (Java 17 or later, [Maven Central](https://central.sonatype.com/namespace/io.github.qaechi)) share one version: import the BOM `io.github.qaechi:qaechi-bom` to keep them in step. Usage: [qaechi-java](https://github.com/qaechi/qaechi-java).

=== "Servers"

    | Module | Command | Runs where | Scale out by |
    |---|---|---|---|
    | **parser API** | `qaechi-parser serve` | Container or service next to your apps, behind your gateway | Replicas behind a load balancer (stateless with a database) |
    | **parser worker** | `qaechi-parser worker --processes N` | Container on CPU nodes | Processes per replica x replicas, up to the topic's partitions |
    | **qaechi-sink** | `qaechi-sink run` | Container near your database | Replicas (one consumer group) |
    | **batch coordinator** | `qaechi-batch serve` | Container near the database and Kafka | One per deployment; runs share it |

    Prebuilt stacks with all of these wired together: [qaechi-stack](https://github.com/qaechi/qaechi-stack).

## Extras { #extras }

=== "qaechi-parser"

    | Extra | Adds |
    |---|---|
    | *(none)* | The engine: CSV and text, plugins |
    | `parse` | PDF, PPTX, XLSX, DOCX, HWPX (Hancom Office), HTML and MHTML, HTTP sources |
    | `html` | Better main-content detection in web pages (leaves out navigation and banners) |
    | `llm` | LLM extraction and grading: local models (Ollama), any OpenAI-compatible endpoint, Claude or Azure OpenAI. The grade can use a different model |
    | `security` | ID numbers become marks before text goes to the model and come back in the result (`QAECHI_MASK_FOR_MODEL`), and are covered in stored quotes (`QAECHI_MASK_OUTPUT`), through qaechi-security |
    | `server` | The HTTP API |
    | `otel` | OpenTelemetry metrics and traces |
    | `kafka` | Queue mode: the worker and publishing from the API |
    | `postgres`, `mysql`, `mongodb` | Shared job and result store; install the one you run |
    | `redis` | Result cache and LLM rate limit shared by every process |
    | `s3` | Sources in AWS S3 or an S3-compatible store (SeaweedFS, Ceph, Cloudflare R2) |
    | `ocr` | Scanned PDF pages and image files (PNG, JPEG, TIFF), read by Tesseract OCR. Needs the Tesseract program; the `-ocr` container tags have it |

    - `qaechi-parser doctor` checks the model server, the model and its context without sending a prompt. Run it after you change a model setting.
    - Embeddings for retrieval are set apart with `QAECHI_EMBEDDING_PROVIDER` (`openai` or `ollama`), so a local chat model can keep its embeddings local too.

=== "qaechi-sink"

    | Extra | Adds |
    |---|---|
    | `kafka` | Reading result events from Kafka (needed to run the sink) |
    | `postgres`, `mysql`, `mongodb` | Writing values and evidence to that database |
    | `parquet` | Parquet files in a folder or in S3, partitioned by date and run |
    | `vectors` | Evidence vectors in PostgreSQL with pgvector, from any OpenAI-compatible embeddings API |
    | `otel` | Metrics: events written, skipped or sent to the dead-letter topic, retries, flush time, vectors |

## Which modules for which feature

| I want to | Modules | Infrastructure | Stack |
|---|---|---|---|
| Parse files inside my Python app | qaechi-parser `[parse]` | none | Library |
| Extract any document type with an LLM, with evidence | qaechi-parser `[llm]` | A local model (Ollama, free) or a paid API | Any |
| Call the parser from Java, Node.js or anything over HTTP | qaechi-parser `[server]` | 1 server | Lite |
| See throughput, latency and evidence quality | `[otel]` + dashboards | VictoriaMetrics, Tempo, Grafana | Lite and up |
| Keep jobs and results across restarts | `[postgres]`, `[mysql]` or `[mongodb]` | Your database | Lite and up |
| Handle high volume with many workers | `[kafka]` + a database extra | Kafka, database | Scale |
| Get results into my database or app automatically | qaechi-sink | Kafka, your database, webhook or object storage (Parquet) | Scale, Batch |
| Publish jobs from other services or languages | qaechi-contracts (schemas) | Kafka | Scale |
| Never lose a request that belongs to a business transaction | outbox + CDC relay | Kafka, CDC | Enterprise |
| Load a large archive once or nightly | batch coordinator | Kafka, object storage | Batch |
| Run archives on a schedule from Airflow | qaechi-batch client | The Batch stack | Batch |
| Extract from web pages (intranet, wiki, public notices) with a link back to each page | qaechi-batch `[crawl]` | Object storage | Batch |
| Search values by meaning, with quote and page | qaechi-sink `[vectors]` | PostgreSQL with pgvector, an embeddings API | Scale, Batch |
| Keep documents and models inside my network | `[llm]` with a local model through Ollama | A GPU, a Mac or a CPU | Any (stacks: `ollama` profile). Networks with no outbound access: Enterprise |
| Read scanned documents and images, and send what OCR read for review | qaechi-parser `[ocr]` and Tesseract | CPU, about 1 s a page | Any (stacks: `QAECHI_PARSER_IMAGE_VARIANT=ocr`) |
| Send documents to a cloud model without their ID numbers | qaechi-parser `[llm,security]` | none | Any (`QAECHI_MASK_FOR_MODEL=external`) |
| Keep ID numbers out of stored results and sink tables | qaechi-parser `[security]` | none | Any (`QAECHI_MASK_OUTPUT`) |
| Find or cover ID numbers in my own text before I store it | qaechi-security | none | Library |
| Measure accuracy on my documents, and compare two models before switching | qaechi-eval `[parse]` | none, or the model you measure | Library, Lite (`eval` profile). Scale and Batch use the same parser and models, so measure on Lite |

