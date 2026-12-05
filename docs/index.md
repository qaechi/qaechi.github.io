---
title: qaechi Foundation
og_title: qaechi — Evidence-verified document extraction engine
description: Open-source, evidence-first document tools. Every extracted value comes back with the exact quote and page it was read from. Start with a library, grow to a Kafka stack, without rewriting your app.
hide: [navigation, toc]
---

<div class="qaechi-hero" markdown>

<img class="qaechi-mark" src="assets/brand/qaechi-avatar.svg" alt="qaechi logo">

# qaechi

<p class="qaechi-say">pronounced <em>"catchy"</em></p>

<p class="qaechi-tagline">Catch the value. Keep the <mark>receipts (evidence)</mark>.</p>

Every AI-extracted value comes with a receipt. The engine checks it against the source, an evaluator
model scores how well it holds up, and when you want to be sure, just turn to the page.

<div class="qaechi-actions" markdown>
[:material-rocket-launch: Quick start (Lite)](start.md){ .md-button .md-button--primary }
[Choose a stack](stacks.md){ .md-button }
[qaechi-parser docs](https://qaechi.github.io/qaechi-parser/){ .md-button }
[:fontawesome-brands-python: PyPI](https://pypi.org/project/qaechi-parser/){ .md-button }
[:fontawesome-brands-github: GitHub](https://github.com/qaechi){ .md-button }
</div>

<p class="qaechi-start-note">One release tag and a filled-in <code>.env</code>: the whole stack is up.</p>

</div>

## Why qaechi

AI can read documents. It cannot show you where it read them. qaechi returns **every value with
the exact quote and page**, checks that the quote is really in the document, and leaves a value
empty rather than guess it.

- **Evidence on every value**, checked against the source
- **Structured or unstructured**: one engine, one result shape
- **One API** from a Python library to a Kafka worker pool
- **Your infrastructure**: your database, your cloud, your model, Apache-2.0

[Why qaechi](why.md)

<div class="qaechi-overview">
<img src="assets/concept/qaechi-overview-en.svg" alt="qaechi overview: structured and unstructured documents are extracted by qaechi-parser, every value passes an evidence check, and only verified values reach the RAG index and your database. An evaluator model (LangChain) grades the evidence, qaechi-batch feeds whole archives through Kafka and writes a report per run (JSON, CSV, HTML), and qaechi-sink also writes a Parquet data lake" width="1090" height="680" loading="lazy">
</div>

## Start small, grow without rewriting

Every stack speaks the same API and the same messages, so moving up is a configuration change,
not a rewrite.

<div class="qaechi-stack-table" markdown>

| Stack | Best for | Components |
|---|---|---|
| [Library](stacks.md#library) | One Python app | Nothing: `pip install qaechi-parser` |
| [Lite](stacks.md#lite) | A team, up to thousands of documents a day | One parser service and dashboards on one small server |
| [Scale](stacks.md#scale) | Many systems, steady high volume | API, workers, Kafka, your database and the sink |
| [Batch](stacks.md#batch) | Whole archives, once or nightly | Scale plus the batch coordinator and object storage |
| [Enterprise](enterprise.md) | Core business flows, regulated data | Scale plus lossless business integration, private LLM, Kubernetes |

</div>

Minimum CPU, memory, disk, OS and Python versions for each: [Choosing a stack](stacks.md#requirements).

## How a document flows

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
flowchart LR
  A["Your app<br/>sends a document"] --> B["qaechi-parser<br/>reads and extracts"]
  B --> C["Each value with<br/>its quote and page"]
  C --> D{"You review<br/>or accept"}
  D --> E["Your database,<br/>ERP or RAG index"]
```

</div>

The parser **proposes**; your application decides. A value without evidence comes back empty
instead of guessed. [Architecture](how-it-works.md)

## Projects

<div class="grid cards" markdown>

-   **qaechi-parser**

    ---

    The extraction engine: library, CLI, HTTP service and Kafka worker.
    PDF, PPTX, XLSX and CSV in; values with `quote` and `page` out.

    [Docs](https://qaechi.github.io/qaechi-parser/)
    [PyPI](https://pypi.org/project/qaechi-parser/)
    [GitHub](https://github.com/qaechi/qaechi-parser)

-   **qaechi-stack**

    ---

    Ready-to-run Lite and Scale stacks with Kafka, PostgreSQL with pgvector, Redis, Grafana
    dashboards, an optional SeaweedFS data lake, security scanning and a load test. Each release
    is one tested set of versions.

    [GitHub](https://github.com/qaechi/qaechi-stack)
    [Deployment guide](deploy.md)

-   **qaechi-sink**

    ---

    Delivers finished jobs, values and evidence into PostgreSQL, Supabase, MySQL, MongoDB, a
    signed webhook, or Parquet files in S3 for a data lake. Writes evidence vectors to pgvector
    for RAG and exports OpenTelemetry metrics.

    [GitHub](https://github.com/qaechi/qaechi-sink)
    [PyPI](https://pypi.org/project/qaechi-sink/)

-   **qaechi-batch**

    ---

    Runs extraction over whole archives: a coordinator that paces, retries and reports each run,
    and a client and CLI to start runs from scripts or Airflow.

    [GitHub](https://github.com/qaechi/qaechi-batch)
    [PyPI](https://pypi.org/project/qaechi-batch/)
    [Batch stack](stacks.md#batch)

-   **qaechi-contracts**

    ---

    The message and API schemas every module speaks, as Python models and JSON Schema for any
    language.

    [GitHub](https://github.com/qaechi/qaechi-contracts)
    [Schemas](schemas/v1/job-message.schema.json)

-   **qaechi-examples**

    ---

    Runnable sample apps calling the parser from Python, Node.js, TypeScript and Java, and an
    Airflow DAG that runs qaechi-batch on a schedule.

    [GitHub](https://github.com/qaechi/qaechi-examples)

</div>

## Contact

- Questions and ideas: [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- Bugs and requests: [Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- Security: [private advisory](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- Enterprise use: [ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=qaechi%20enterprise)

