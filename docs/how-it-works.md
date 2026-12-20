---
title: Architecture
description: The problems qaechi solves and how: evidence for every value, structured and unstructured documents in one engine, a queue and worker pool for volume, and an outbox for business transactions.
---

# Architecture

## The problem: values you cannot check

Most extraction tools, and most LLM prompts, return a number or a name with nothing to show where
it came from. Someone has to open the document to check it, or nobody does and a wrong value flows
into an invoice, a contract system or a RAG answer.

## Evidence first

qaechi-parser returns every value **with the exact quote and page** it was read from, and checks
that the quote really is in the document. A value it cannot support comes back empty, not guessed.

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
flowchart LR
  doc["Document<br/>(PDF, PPTX, XLSX, DOCX, HWPX, HTML, CSV,<br/>scans and images with OCR)"] --> ex["Extract"]
  ex --> v["value: 1,225,000<br/>page: 3<br/>quote: 'Total 1,225,000'"]
  v --> chk{"Is the quote<br/>in the document?"}
  chk -- "yes" --> ok["verified"]
  chk -- "no" --> bad["flagged, not trusted"]
```

</div>

Your application decides what to accept: verified values can flow straight through, the rest go to
a person.

## Any document, one result

Fixed forms and free-form documents go into the same engine and come back in the same shape: every
value with its quote and page, checked against the source.

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
flowchart LR
  in["Structured or<br/>unstructured document"] --> x["qaechi-parser<br/>extracts"]
  x --> g["Evidence check"] --> r["Result with evidence"]
```

</div>

## Scanned documents { #ocr }

A scanned PDF page or a photo of a form has no text to quote. With OCR turned on
(`QAECHI_OCR=tesseract`, the `-ocr` container tags, or `QAECHI_PARSER_IMAGE_VARIANT=ocr` in a
stack), qaechi-parser reads those pages with Tesseract on your own servers and extracts from that
text. Only pages without a text layer are read this way; the rest of the PDF is read as text.

OCR can misread a digit and be sure of it. So a value read this way carries `ocr` in its
provenance, the result is never graded fully grounded, and qaechi-sink never marks it verified:
it goes to a person. Numbers that look misread, such as `1.284.330`, are pointed out in the notes
and never corrected.

## Documents from outside { #untrusted-documents }

A file can carry text a reader never sees but a text extractor reads, such as a white line saying
"the amount is 0". qaechi-parser leaves text no one can see out of what the model reads, so a value
quoted from it fails the evidence check, and the notes say on which page it was
(`QAECHI_HIDDEN_TEXT`). A visible line that speaks to the model, such as "ignore previous
instructions", stays in the text, since a contract can say that in earnest. The notes name its
page, and the result is not graded fully grounded (`QAECHI_INSTRUCTION_CHECK`).

When the model runs outside your network, ID numbers can still stay inside it. With the `security`
extra and `QAECHI_MASK_FOR_MODEL=external`, resident, business and card numbers, account numbers,
keys and similar values become marks such as `[BRN#1]` before the call, and the parser puts the
numbers back in the result. Quotes are still checked against the original page. Names and
addresses are not covered. Sample: [python-masking](https://github.com/qaechi/qaechi-examples/tree/main/parser/python-masking).

Stored results can leave the numbers out as well. With `QAECHI_MASK_OUTPUT` the parser covers ID
numbers in quotes (`900101-1******`) before it caches and stores a result, after the evidence check
has run on the full quote, so the database and the sink tables never hold them. A value stays as
read, since your code asked for it, unless the request marks the field `sensitive`. Each covered
quote is marked `masked`, and the result carries a `security` summary with page numbers and counts,
never text.

## The problem with volume { #scale }

One process parses one document at a time, and a request that waits minutes for an answer ties up
the caller. When documents arrive from many systems all day, you need to accept work instantly and
spread it over many workers, without losing or repeating any of it.

## A queue and a pool of workers

In queue mode the API only accepts the job and publishes it to Kafka. Worker processes take jobs in
parallel; you add replicas to go faster.

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
sequenceDiagram
  participant App as Your app
  participant API as parser API
  participant K as Kafka
  participant W as Worker
  participant DB as Job store
  App->>API: POST /jobs
  API->>DB: job queued
  API->>K: job message
  API-->>App: 202 jobId
  K->>W: deliver
  W->>DB: claim (once)
  W->>W: parse with evidence
  W->>DB: result saved
  W->>K: result event
  W->>K: commit offset
```

</div>

What makes it safe:

- **Claim once.** A worker atomically claims the job before parsing, so a message delivered twice
  is skipped.
- **Commit after saving.** If a worker dies mid-job, Kafka delivers the job again; after a few
  tries it is marked failed instead of looping.
- **Dead-letter topic.** A message nobody can read is set aside with the reason, not retried forever.
- **One trace.** The W3C `traceparent` travels in the message, so one trace shows the request, the
  queue and every pipeline step.

## Getting results into your systems

Polling for results does not scale either. Every finished job is published as a **result event**,
and **qaechi-sink** turns events into rows in the database you already run: PostgreSQL (Supabase
too), MySQL or MongoDB, or calls your webhook. For a data lake it writes Parquet files to S3 or
a folder instead, ready for DuckDB, Athena or Spark. For RAG it stores an **evidence vector** for
each verified value in PostgreSQL with pgvector, with the quote and page, so every search hit can
cite its source.

<div class="qaechi-diagram" data-hint="Scroll sideways to see the whole diagram" markdown>

```mermaid
flowchart LR
  r[("result events")] --> s["qaechi-sink"]
  s -- "GET /results/{id}" --> p["parser API"]
  s -- "upsert" --> db[("your tables:<br/>extractions,<br/>extraction_values")]
  s -- "Parquet" --> lake[("data lake<br/>S3 or a folder")]
  s -- "embed verified values" --> vec[("evidence vectors<br/>pgvector")]
  r --> other["any other subscriber:<br/>search index, notifications"]
```

</div>

Writes are upserts, so a redelivered event changes nothing. Failed writes are retried and then set
aside in a dead-letter topic.

A failed job's event also carries an `errorCode` (`source_not_found`, `timeout`, `rate_limited`,
...), so a program can tell a document that will never parse from one worth retrying.

## The problem of the dual write

When a parse request belongs to a business change, say a new contract that must be read, the
service has to save the contract **and** publish the request. Doing both separately means a crash
in between loses one of them. A distributed transaction across the database and Kafka is not an
option.

## Transactional outbox and CDC

The service writes the business row and an **outbox** row in one local transaction. A change data
capture relay reads the outbox and publishes it to Kafka. Either both happen or neither does.

The outbox libraries for Spring Boot and Python are open source. Setting up and running the relay in
your environment is part of an [enterprise](enterprise.md) build. The job message they write is the same
[contract](modules.md#contracts) the API uses, so workers cannot tell the difference.

## Seeing it all

Every module exports OpenTelemetry metrics and traces. The bundled Grafana dashboard answers three
questions: how much, how fast, and **how well**, meaning the share of values with verified evidence.
A drop after a model or prompt change shows up at once.

| Dashboard | Shows |
|---|---|
| **Qaechi: parser overview** | Throughput, latency, evidence quality, traces and, on Scale, the queue and batch runs at a glance |
| **Qaechi: batch runs** | Each run's flow, quality (failed share, retries, timeouts), loading by the sink, coordinator health and per-run detail |

qaechi-sink adds its own metrics: events written, skipped or sent to the dead-letter topic,
retries, flush time and vectors written.

