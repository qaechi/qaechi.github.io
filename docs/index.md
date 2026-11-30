---
title: Qaechi Foundation
description: Open-source, evidence-first document tools. Every extracted value comes back with the exact quote and page it was read from. Start with a library, grow to a Kafka stack, without rewriting your app.
hide: [navigation, toc]
---

<div class="qaechi-hero" markdown>

<img class="qaechi-mark" src="assets/brand/qaechi-avatar.svg" alt="">

# qaechi

<p class="qaechi-say">pronounced <em>"catchy"</em></p>

Open-source tools for document extraction you can ==check==.
Every value comes back with the exact quote and page it was read from.

<div class="qaechi-actions" markdown>
[Choose a stack](stacks.md){ .md-button .md-button--primary }
[qaechi-parser docs](https://qaechi.github.io/qaechi-parser/){ .md-button }
[:fontawesome-brands-github: GitHub](https://github.com/qaechi){ .md-button }
</div>

</div>

## Start small, grow without rewriting

Every stack speaks the same API and the same messages, so moving up is a configuration change,
not a rewrite.

<div class="qaechi-ladder" markdown>

<div markdown>

### Library

<p class="qaechi-for">One app, a few documents at a time</p>

`pip install qaechi-parser` and call it in your Python code. No server.

[How](stacks.md#library)

</div>

<div markdown>

### Lite

<p class="qaechi-for">A team, up to thousands of documents a day</p>

One parser service with metrics, traces and a Grafana dashboard. One small server.

[How](stacks.md#lite)

</div>

<div markdown>

### Scale

<p class="qaechi-for">Continuous high volume, several systems</p>

Kafka, a pool of workers, your database and results delivered by a sink.

[How](stacks.md#scale)

</div>

<div class="qaechi-contact" markdown>

### Enterprise

<p class="qaechi-for">Core business flows, regulated data</p>

Outbox and CDC so no request is lost, private LLMs, Kubernetes, support.

[Contact us](enterprise.md)

</div>

</div>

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
instead of guessed. [How it works](how-it-works.md)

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

    Ready-to-run Lite and Scale stacks with Kafka, PostgreSQL, Grafana dashboards, security
    scanning and a load test.

    [GitHub](https://github.com/qaechi/qaechi-stack)
    [Deploy guide](deploy.md)

-   **qaechi-sink**

    ---

    Delivers finished jobs, values and evidence into PostgreSQL, Supabase, MySQL, MongoDB or a
    signed webhook.

    [GitHub](https://github.com/qaechi/qaechi-sink)

-   **qaechi-contracts**

    ---

    The message and API schemas every module speaks, as Python models and JSON Schema for any
    language.

    [GitHub](https://github.com/qaechi/qaechi-contracts)
    [Schemas](schemas/v1/job-message.schema.json)

-   **qaechi-examples**

    ---

    Runnable sample apps calling the parser from Python, Node.js, TypeScript and Java.

    [GitHub](https://github.com/qaechi/qaechi-examples)

</div>

## Roadmap

| Stage | What ships | Status |
|---|---|---|
| 0. Official release | qaechi-parser on PyPI with signed provenance | Done (2.0) |
| A. Observability | OpenTelemetry metrics and traces, Lite stack with Grafana | Done (2.1) |
| B. Scale | Kafka queue mode and workers (2.2); PostgreSQL, MySQL and MongoDB stores; contracts, sink and load test; then result cache and LLM rate limits | **In progress** |
| C. Batch | Batch coordinator, progress and reports, Parquet and pgvector output | Planned |
| D. Enterprise | Transactional outbox for Spring Boot and Python, CDC, Kibana, Helm, Maven Central | Planned |

## Contact

- Questions and ideas: [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- Bugs and requests: [Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- Security: [private advisory](https://github.com/qaechi/qaechi-parser/security/advisories/new)
- Enterprise use: [ceo.cntsoft@gmail.com](mailto:ceo.cntsoft@gmail.com?subject=Qaechi%20enterprise)

[한국어](ko/index.md)
