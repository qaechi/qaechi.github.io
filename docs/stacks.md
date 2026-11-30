---
title: Choose a stack
description: Which Qaechi modules to run, from a Python library to a Kafka stack with a pool of workers, and when to talk to us about enterprise use.
---

# Choose a stack

Pick the smallest stack that fits today. Each one uses the same API and the same messages
([qaechi-contracts](modules.md#contracts)), so your application code does not change when you move up.

| | Library | Lite | Scale | Batch | Enterprise |
|---|---|---|---|---|---|
| **For** | One Python app | A team, PoC, internal tool | Many systems, steady high volume | Large one-off or nightly loads | Core business flows |
| **Volume** | A few at a time | Up to a few thousand a day | Tens of thousands a day and up | Hundreds of thousands per run | Any |
| **You run** | Nothing | 1 parser service + dashboards | API, workers, Kafka, a database, sink | Coordinator, workers, Kafka, storage | Scale + outbox, CDC, Kubernetes |
| **Servers** | Your app's | 1 small server | 1 large or several | Several, temporary | Your platform |
| **Status** | Available | Available | Available | Planned | [Contact us](enterprise.md) |

## Minimum requirements { #requirements }

| | Library | Lite | Scale, one host | Scale, production |
|---|---|---|---|---|
| **OS** | Linux, macOS or Windows | 64-bit Linux, x86_64 or arm64: Ubuntu 22.04+, Debian 12+, RHEL or Rocky 9+ (macOS, Windows with WSL 2 for development) | Same as Lite | Same, or Kubernetes 1.30+ |
| **Python** | 3.11 or later (tested on 3.11, 3.12, 3.13) | Not needed: the images include Python 3.13 | Not needed | Not needed |
| **Containers** | None | Docker Engine 27+ with Compose v2 | Docker Engine 27+ with Compose v2 | Docker or Kubernetes 1.30+ |
| **CPU** | 1 vCPU | 2 vCPU (4 recommended) | 4 vCPU (8 recommended) | Per component, see [Deploy](deploy.md#by-component-production) |
| **Memory** | 1 GB | 4 GB (8 recommended) | 8 GB (16 recommended) | Per component |
| **Disk** | 1 GB free | 20 GB SSD (50 recommended) | 50 GB SSD (100 recommended) | Per component, SSD |
| **Network** | Your LLM endpoint, only for the LLM route | Plus PyPI and Docker Hub while building | Same as Lite | Same, plus a managed Kafka and database if you use them |

These are starting points for the parser route. Large PDFs need more memory per worker; measure
your own documents with `scripts/loadtest.py` in [qaechi-stack](https://github.com/qaechi/qaechi-stack).
Ports, placement and production sizes: [Deploy](deploy.md).

## Library { #library }

**Use it when** one Python application parses documents itself and waits for the answer.

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
flowchart LR
  app["Your Python app"] -- "qp.parse(file)" --> lib["qaechi-parser<br/>(in your process)"]
  lib --> res["Values with<br/>quote and page"]
  res --> app
```

</div>

1. `pip install "qaechi-parser[parse]"` (add `llm` for LLM extraction).
2. Call `qaechi.parser.parse_file(path, doc_type)` and get an `Extraction` back.
3. Store it however you like.

Nothing else to run. Move to Lite when other languages or services need it, or when you want to
see throughput and quality on a dashboard.

## Lite { #lite }

**Use it when** several apps or a small team send documents over HTTP, and you want to see what
the parser is doing.

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
flowchart LR
  subgraph yours["Your side"]
    app["Apps in any language"]
  end
  subgraph lite["Lite stack, one server"]
    api["qaechi-parser<br/>HTTP service"]
    obs["Metrics, traces,<br/>Grafana dashboard"]
  end
  app -- "1. POST /jobs" --> api
  api -- "2. jobId at once" --> app
  app -- "3. GET /jobs/{id}, /results/{id}" --> api
  api -. "metrics and traces" .-> obs
```

</div>

1. Your app posts a job and gets a job ID right away; parsing runs in the background.
2. It polls the job, then reads the result: every value with its quote and page.
3. The dashboard shows jobs per minute, p95, and the share of values with verified evidence.

**Run:** [qaechi-stack](https://github.com/qaechi/qaechi-stack), `stacks/lite`. Results live in memory
by default; set `QAECHI_DATABASE_URL` to keep them in PostgreSQL, MySQL or MongoDB.

## Scale { #scale }

**Use it when** documents arrive all day from several systems, a single process cannot keep up,
or results must land in your own database without polling.

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
flowchart LR
  app["Your apps"]
  db[("Your database<br/>PostgreSQL, Supabase,<br/>MySQL, MongoDB<br/>or a webhook")]
  subgraph scale["Scale stack"]
    api["parser API"]
    jobs[("Kafka<br/>jobs")]
    w["workers x N"]
    results[("Kafka<br/>results")]
    sink["qaechi-sink"]
  end
  app -- "1. POST /jobs" --> api
  api -- "2. publish" --> jobs
  jobs --> w
  w -- "3. result event" --> results
  results --> sink
  sink -- "4. values and evidence" --> db
```

</div>

1. Your app posts a job as before. The API stores it and publishes it to Kafka.
2. A pool of worker processes parses in parallel. Add replicas to go faster.
3. Each finished job becomes a result event. Any service can subscribe to it.
4. **qaechi-sink** writes the values, pages and quotes into your database, or calls your webhook.
5. Your app reads the results where it already reads its data.

Redelivered messages are skipped, crashed jobs are retried a bounded number of times, and
unreadable messages go to a dead-letter topic. Details: [How it works](how-it-works.md#scale).

**Run:** [qaechi-stack](https://github.com/qaechi/qaechi-stack), `stacks/scale`. In production, point it at
a managed Kafka (for example Amazon MSK) and your managed database.

## Batch <span class="badge badge--plan">planned</span> { #batch }

**Use it when** you load a large archive once, or every night, for example to build a RAG index.

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
flowchart LR
  m["Manifest<br/>(100k files)"] --> c["batch coordinator"]
  c -- "split" --> jobs[("Kafka jobs")]
  jobs --> w["workers x N<br/>(scaled up for the run)"]
  w --> results[("results")]
  results --> c
  results --> sink["sink"] --> out[("Parquet, pgvector,<br/>your database")]
  c --> rep["Progress and<br/>final report"]
```

</div>

Same workers and sink as Scale, plus a coordinator that splits the manifest, tracks progress and
writes a report. Planned for stage C.

## Enterprise { #enterprise }

**Use it when** a parse request is part of a business transaction (an order, a claim, a contract)
and must never be lost, or when data may not leave your network.

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
flowchart LR
  subgraph svc["Your service, one transaction"]
    biz["business row<br/>(order, claim)"]
    out["outbox row<br/>(parse request)"]
  end
  svc --> cdc["CDC relay<br/>(Eventuate, Debezium)"]
  cdc --> jobs[("Kafka jobs")]
  jobs --> w["workers x N"]
  w --> results[("results")]
  results --> sink["sink"] --> back[("your database")]
```

</div>

The business change and the parse request commit together, and change data capture publishes the
request. No dual write, no lost request. Add a private LLM, Kubernetes with autoscaling on queue
lag, and ELK. [Talk to us](enterprise.md).

