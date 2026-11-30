---
title: Qaechi Foundation
description: Open-source, evidence-first document tools. Every extracted value comes back with the exact quote and page it was read from.
hide: [navigation, toc]
---

<div class="qaechi-hero" markdown>

<img class="qaechi-mark" src="assets/brand/qaechi-avatar.svg" alt="">

# qaechi

<p class="qaechi-say">pronounced <em>"catchy"</em></p>

Open-source tools for document extraction you can ==check==.
Every value comes back with the exact quote and page it was read from.

[qaechi-parser docs](https://qaechi.github.io/qaechi-parser/){ .md-button .md-button--primary }
[:fontawesome-brands-github: GitHub](https://github.com/qaechi){ .md-button }

</div>

## Projects

<div class="grid cards" markdown>

-   :material-marker:{ .lg .middle } **qaechi-parser**

    ---

    Evidence-first document extraction engine for RAG and business systems.
    PDF, PPTX, XLSX and CSV in; values with `quote` and `page` out.
    `pip install qaechi-parser`

    [:simple-pypi: PyPI](https://pypi.org/project/qaechi-parser/) &nbsp;
    [:octicons-book-24: Docs](https://qaechi.github.io/qaechi-parser/) &nbsp;
    [:fontawesome-brands-github: Repository](https://github.com/qaechi/qaechi-parser) &nbsp;
    [:octicons-tag-24: Releases](https://github.com/qaechi/qaechi-parser/releases)

-   :material-application-brackets:{ .lg .middle } **qaechi-examples**

    ---

    Runnable sample apps that use qaechi-parser from Python, Node.js, TypeScript and Java.
    Copy one into your project; every sample is tested against the latest release.

    [:fontawesome-brands-github: Repository](https://github.com/qaechi/qaechi-examples) &nbsp;
    [:octicons-book-24: Guide](https://qaechi.github.io/qaechi-parser/latest/use-from-your-app/)

-   :material-chart-timeline-variant:{ .lg .middle } **qaechi-stack**

    ---

    Ready-to-run stacks: the parser with metrics, traces and Grafana dashboards for throughput,
    latency and evidence quality. Lite for one service, Scale for Kafka and a pool of workers.

    [:fontawesome-brands-github: Repository](https://github.com/qaechi/qaechi-stack) &nbsp;
    [:octicons-book-24: Observability](https://qaechi.github.io/qaechi-parser/latest/observability/)

</div>

## Roadmap

| Stage | What ships | Status |
|---|---|---|
| **0. Official release** | qaechi-parser on PyPI with signed provenance | **Done** (2.0.0) |
| **A. Observability** | OpenTelemetry metrics and traces, Lite stack with Grafana | **Done** (2.1.0) |
| **B. Scale** | Kafka workers and PostgreSQL with a Scale stack (done in 2.2.0), then a result cache, LLM rate limits and throughput benchmarks | **In progress** |
| C. Batch | Batch coordinator, progress and reports, Parquet and pgvector output | Planned |
| D. Enterprise | Transactional outbox for Spring Boot and Python, CDC, Kibana, Helm, Maven Central | Planned |

## Contact

- Questions and ideas: [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions)
- Bugs and requests: [Issues](https://github.com/qaechi/qaechi-parser/issues/new/choose)
- Security: [private advisory](https://github.com/qaechi/qaechi-parser/security/advisories/new)
