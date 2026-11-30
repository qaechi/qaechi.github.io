---
title: Why Qaechi
description: AI can read documents but cannot prove what it read. Qaechi returns every value with its quote and page, checks it against the source, and runs on your own infrastructure.
---

# Why Qaechi

## AI can read your documents. It cannot prove what it read.

Extraction is easy to demo and hard to trust. A model returns a total, a date or a party name, and
someone still has to open the PDF to check it, or nobody does and a wrong number reaches an
invoice, a contract system or a RAG answer. **"Probably right" is not good enough for business data.**

Qaechi is built the other way round: **no value without evidence.**

## What sets Qaechi apart

<div class="grid cards" markdown>

-   **Evidence on every value**

    ---

    Every value comes back with the exact quote and page it was read from. Reviewers check a line,
    not a document.

-   **Verified, not trusted**

    ---

    Qaechi checks that each quote really is in the source. Quotes the model invented are flagged,
    and a value it cannot support comes back empty, never guessed.

-   **Zero tokens when a parser fits**

    ---

    Known formats go through exact parsers: no LLM, no cost, same answer every time. The LLM handles
    only what parsers cannot, and still has to cite its evidence.

-   **One API, from laptop to cluster**

    ---

    The same request and result shapes as a Python library, an HTTP service or a Kafka worker pool.
    Growing is a configuration change, not a rewrite.

-   **Your infrastructure**

    ---

    Your database (PostgreSQL, Supabase, MySQL, MongoDB), your cloud or data center, your model,
    including local ones. Apache-2.0, no vendor lock-in.

-   **Quality you can measure**

    ---

    Dashboards show not only how many and how fast, but **how well**: the share of values with
    verified evidence. A drop after a model or prompt change shows up at once.

</div>

## By design

<div class="qaechi-facts" markdown>

<div markdown>
**Every value**

carries a quote and a page, or is empty
</div>

<div markdown>
**0 tokens**

on the parser route
</div>

<div markdown>
**1 API**

across library, Lite and Scale
</div>

<div markdown>
**4 targets**

PostgreSQL, MySQL, MongoDB, webhook
</div>

<div markdown>
**Apache-2.0**

open source, every module
</div>

<div markdown>
**Signed releases**

PyPI trusted publishing with provenance
</div>

</div>

## Qaechi and the usual ways

| | **Qaechi** | Prompting an LLM yourself | OCR and templates | Cloud document AI services |
|---|---|---|---|---|
| Evidence for each value | **Quote and page** | No | Field position | Varies by service |
| Checks the evidence against the source | **Yes** | No | Not applicable | Rarely |
| New layouts without new templates | **Yes** (LLM route) | Yes | No: a template per layout | Often needs training |
| Cost on formats you know | **Zero tokens** (parser route) | Tokens on every document | Low | Fee per page |
| Runs inside your network | **Yes**, with a local model | Only with a self-hosted model | Yes | No |
| Results in your own database | **Built in** (sink) | You build it | You build it | Through their API |
| Accuracy you can watch | **Built in** (evidence dashboard) | You build it | Rarely | In their console |
| Lock-in | **None**, Apache-2.0 | Model vendor | Template tool | High |

The point is not that the others are bad. It is that only one of them gives you a reason to
believe each value.

## Built for production

- **Nothing lost, nothing twice.** Jobs are claimed atomically, offsets are committed only after
  the result is saved, and unreadable messages go to a dead-letter topic with the reason.
- **Results land where your systems already look.** The sink upserts every job, value, page and
  quote into your database or calls your signed webhook.
- **Secure supply chain.** Releases are built and signed in CI; every container image is pinned and
  scanned, and fails the build on fixable high or critical vulnerabilities.
- **Private by default.** Temporary copies of documents are deleted after each job, document text
  never goes to logs, and the API is never meant to face the internet.
- **Observable end to end.** One OpenTelemetry trace follows a document from the API through Kafka
  to every pipeline step.

## Fits your stack

| | Works with |
|---|---|
| Languages | Python library; Java, Node.js, TypeScript and anything else over HTTP; JSON Schema for every message |
| Messaging | Apache Kafka, Amazon MSK and other Kafka-compatible services |
| Databases | PostgreSQL, Supabase, Neon, Amazon RDS and Aurora, MySQL, MariaDB, MongoDB, Atlas, DocumentDB |
| Models | Any OpenAI-compatible endpoint, cloud or local |
| Observability | OpenTelemetry: Grafana, Prometheus, VictoriaMetrics, Tempo, Elastic, Datadog and others |
| Deployment | Docker Compose today; Kubernetes with Helm and autoscaling for enterprise |

## Ready to evaluate?

<div class="qaechi-actions" markdown style="justify-content:flex-start">
[Choose a stack](stacks.md){ .md-button .md-button--primary }
[Try the parser](https://qaechi.github.io/qaechi-parser/){ .md-button }
[Talk to us](enterprise.md){ .md-button }
</div>
