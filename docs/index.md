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
</div>

<p class="qaechi-start-note">One release tag and a filled-in <code>.env</code>: the whole stack is up.</p>

<div class="qaechi-links" markdown>
[:fontawesome-brands-github:](https://github.com/qaechi "GitHub"){ aria-label="GitHub" }
[:fontawesome-brands-python:](https://pypi.org/project/qaechi-parser/ "PyPI"){ aria-label="PyPI" }
[:simple-apachemaven:](https://central.sonatype.com/namespace/io.github.qaechi "Maven Central"){ aria-label="Maven Central" }
[:fontawesome-brands-instagram:](https://www.instagram.com/legacyadaptor/ "Instagram @legacyadaptor"){ aria-label="Instagram @legacyadaptor" }
[:fontawesome-brands-threads:](https://www.threads.com/@legacyadaptor "Threads @legacyadaptor"){ aria-label="Threads @legacyadaptor" }
</div>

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

<!-- overview:start -->
<!-- Written by tools/make_overview.py: edit CARDS there. -->
<div class="qaechi-overview" data-label="qaechi stacks">
<img src="assets/concept/qaechi-stack-library-en.svg" alt="qaechi Library: your app imports qaechi-parser as a Python library; every extracted value passes the evidence check, and only verified values reach the RAG index and your DB" width="1090" height="680" loading="lazy" data-name="Library" data-tag="Python library">
<img class="is-default" src="assets/concept/qaechi-stack-lite-en.svg" alt="qaechi Lite: on one server, the parser API and dashboards are added, and your apps call extraction over the API" width="1090" height="680" loading="lazy" data-name="Lite" data-tag="One server">
<img src="assets/concept/qaechi-stack-scale-en.svg" alt="qaechi Scale: Kafka, parser workers and qaechi-sink are added for steady high volume, and the sink writes to your DB and the RAG index" width="1090" height="680" loading="lazy" data-name="Scale" data-tag="Large-scale, always on">
<img src="assets/concept/qaechi-stack-batch-en.svg" alt="qaechi Batch: qaechi-batch feeds a whole document archive, or the web pages it crawls, through Kafka and writes a report per run, and qaechi-sink also writes a Parquet data lake" width="1090" height="680" loading="lazy" data-name="Batch" data-tag="Whole archives in bulk">
<img src="assets/concept/qaechi-stack-enterprise-en.svg" alt="qaechi Enterprise: a parse request committed with the business transaction reaches Kafka through a CDC relay with nothing lost, and parser workers that scale on Kubernetes use an in-house LLM; settings are not shown" width="1090" height="680" loading="lazy" data-name="Enterprise" data-tag="Large-scale, tied to transactions">
</div>
<!-- overview:end -->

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
    PDF, PPTX, XLSX, DOCX, HWPX, HTML and CSV in, scans and images too with OCR; values with
    `quote` and `page` out.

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
    a client and CLI to start runs from scripts or Airflow, and a crawler that turns web pages into
    a run.

    [GitHub](https://github.com/qaechi/qaechi-batch)
    [PyPI](https://pypi.org/project/qaechi-batch/)
    [Batch stack](stacks.md#batch)

-   **qaechi-contracts**

    ---

    The message and API schemas every module speaks, as Python models and JSON Schema for any
    language.

    [GitHub](https://github.com/qaechi/qaechi-contracts)
    [Schemas](schemas/v1/job-message.schema.json)

-   **qaechi-java**

    ---

    Java 17+ libraries on Maven Central: the contracts as records, a parser HTTP client, a
    transactional outbox, and Spring Boot starters for both. One BOM keeps them in step.

    [GitHub](https://github.com/qaechi/qaechi-java)
    [Maven Central](https://central.sonatype.com/namespace/io.github.qaechi)

-   **qaechi-outbox**

    ---

    Saves a parse request in the same transaction as your own data (PostgreSQL, MySQL), so no
    request is lost on the way to Kafka. Shares its table with the Java outbox.

    [GitHub](https://github.com/qaechi/qaechi-outbox)
    [PyPI](https://pypi.org/project/qaechi-outbox/)

-   **qaechi-examples**

    ---

    Runnable sample apps calling the parser from Python, Node.js, TypeScript and Java, and an
    Airflow DAGs that run qaechi-batch on a schedule, one of them over a crawled site.

    [GitHub](https://github.com/qaechi/qaechi-examples)

</div>

## Contact

- Questions and ideas: [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- Bugs and requests: [Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- Security: [private advisory](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- Short videos and new posts: [Instagram](https://www.instagram.com/legacyadaptor/) and [Threads](https://www.threads.com/@legacyadaptor) (@legacyadaptor)
- Enterprise use: [ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=qaechi%20enterprise)

