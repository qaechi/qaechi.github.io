---
title: qaechi Foundation
og_title: qaechi — Evidence-verified document extraction engine
description: Open-source, evidence-first document tools. Every extracted value comes back with the exact quote and page it was read from. Start with a library, grow to a Kafka stack, without rewriting your app.
hide: [navigation, toc]
---

<div class="qaechi-vhero" markdown>
<div class="qaechi-vhero__text" markdown>

# Every value comes back with its source

<p class="qaechi-say">qaechi is pronounced <em>"catchy"</em></p>

<p lang="en">Drop in a contract, an invoice or a Korean HWPX letter. qaechi pulls out the values you need and returns each one with the sentence and page it came from. The video shows a review app built on it, in the order you would use it.</p>

<div class="qaechi-actions" markdown>
[:material-rocket-launch: Quick start (Lite)](start.md){ .md-button .md-button--primary }
[Choose a stack](stacks.md){ .md-button }
</div>

<p class="qaechi-free" markdown="span">Every stack is open source and free. For large-scale operation or a company-wide rollout, [contact us](enterprise.md#inquiry).</p>

<div class="qaechi-links" markdown>
[:fontawesome-brands-github:](https://github.com/qaechi "GitHub"){ aria-label="GitHub" }
[:fontawesome-brands-python:](https://pypi.org/project/qaechi-parser/ "PyPI"){ aria-label="PyPI" }
[:simple-apachemaven:](https://central.sonatype.com/namespace/io.github.qaechi "Maven Central"){ aria-label="Maven Central" }
[:fontawesome-brands-instagram:](https://www.instagram.com/legacyadaptor/ "Instagram @legacyadaptor"){ aria-label="Instagram @legacyadaptor" }
[:fontawesome-brands-threads:](https://www.threads.com/@legacyadaptor "Threads @legacyadaptor"){ aria-label="Threads @legacyadaptor" }
</div>

</div>
<figure class="qaechi-vhero__demo">
<div class="qaechi-browser"><div class="qaechi-browser__bar" aria-hidden="true"><b></b><b></b><b></b><span>review.example.com/documents/new</span></div><video class="qaechi-vhero__video" muted playsinline loop preload="auto" poster="assets/home/demo_desktop_en_poster.jpg" src="assets/home/demo_desktop_en.mp4" aria-label="A review app: a document is uploaded, values are filled in, and each value shows its sentence and page, an AI grader checks the values against the document and answers yes, and later the saved row is found again by amount and by what its clause says, with its quote, without opening the file"></video></div>
<div class="qaechi-chapters" role="group" aria-label="Parts of the video"><button type="button" data-i="0"><i><b></b></i>Upload</button><button type="button" data-i="1"><i><b></b></i>Extract</button><button type="button" data-i="2"><i><b></b></i>AI grade</button><button type="button" data-i="3"><i><b></b></i>Evidence</button><button type="button" data-i="4"><i><b></b></i>Blank</button><button type="button" data-i="5"><i><b></b></i>Save</button><button type="button" data-i="6"><i><b></b></i>Search</button></div>
<figcaption>A review app built on the qaechi API. Company names, amounts and the document are examples.</figcaption>
</figure>
</div>

<div class="qaechi-feats">
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:208%;--l:-108%;--t:-22%"><video data-from="11" data-to="14" muted playsinline preload="metadata" src="assets/home/demo_desktop_en.mp4" aria-hidden="true"></video></div><h3>Click a value, see the sentence</h3><p>Click page 3 next to a value and the source sentence appears right under it.</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:185%;--l:-90%;--t:-54%"><video data-from="14" data-to="17" muted playsinline preload="metadata" src="assets/home/demo_desktop_en.mp4" aria-hidden="true"></video></div><h3>No evidence, no value</h3><p>A value the document does not state is not guessed. It is left empty and marked No evidence.</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:178%;--l:-73%;--t:-44%"><video data-from="8.4" data-to="10" muted playsinline preload="metadata" src="assets/home/demo_desktop_en.mp4" aria-hidden="true"></video></div><h3>A second AI grades it</h3><p>An AI grader compares the values with the document and answers yes or no. The quotes are checked separately, by rule.</p></div>
<div class="qaechi-feat"><div class="qaechi-feat__clip" style="--w:145%;--l:-27%;--t:-15%"><video data-from="19.8" data-to="20.8" muted playsinline preload="metadata" src="assets/home/demo_desktop_en.mp4" aria-hidden="true"></video></div><h3>Saved with its source</h3><p>Approved values go into your database with the document and page attached.</p></div>
</div>

<div class="qaechi-both">
<div class="qaechi-both__text"><h2 class="qaechi-both__title">The same evidence on a laptop and a phone</h2><p lang="en">There is one result format, so whatever screen you build, each value arrives with the same sentence and page.</p><p class="qaechi-both__note">Both screens are examples built on the qaechi API.</p></div>
<div class="qaechi-both__devs"><div class="qaechi-browser"><div class="qaechi-browser__bar" aria-hidden="true"><b></b><b></b><b></b><span>review.example.com</span></div><video muted playsinline loop preload="metadata" poster="assets/home/demo_desktop_en_poster.jpg" src="assets/home/demo_desktop_en.mp4" aria-hidden="true"></video></div><div class="qaechi-phone"><video muted playsinline loop preload="metadata" poster="assets/home/demo_mobile_en_poster.jpg" src="assets/home/demo_mobile_en.mp4" aria-hidden="true"></video></div></div>
</div>

## Run it yourself for free, and bring us in as you grow { #plans }

<div class="qaechi-plans" markdown>

<div class="qaechi-plan" markdown>

<p class="qaechi-plan__tag"><span>license</span><span>Free</span></p>

### Run it yourself

Every stack from Library to Batch is open source. Company use and high volume cost nothing.

- The whole Library, Lite, Scale and Batch stacks
- A tested set of versions in every release
- Help through the docs and GitHub Discussions

[Quick start (Lite)](start.md){ .md-button .md-button--primary }

</div>

<div class="qaechi-plan qaechi-plan--together" markdown>

<p class="qaechi-plan__tag"><span>support</span><span>Contact us</span></p>

### Build it with us

When the scale is more than you want to run alone, or qaechi goes into a core business process, we work with you from design through build and operation.

- Lossless requests tied to your business transactions
- Air-gapped networks, private LLMs, scaling on Kubernetes
- Capacity sizing on your real documents
- Technical support and incident response

[Contact us](enterprise.md#inquiry){ .md-button }

</div>

</div>

### When to contact us { #when-to-contact }

<div class="qaechi-when" markdown>

- Documents arrive in steady high volume and you need throughput and servers sized in advance
- qaechi has to connect to core systems such as ERP or document management
- Regulated data means running in an air-gapped network or with a private LLM
- You need incident response and technical support in production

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

| Stack | Best for | Components | Support |
|---|---|---|---|
| [Library](stacks.md#library) | One Python app | Nothing: `pip install qaechi-parser` | Free, community |
| [Lite](stacks.md#lite) | A team, up to thousands of documents a day | One parser service and dashboards on one small server | Free, community |
| [Scale](stacks.md#scale) | Many systems, steady high volume | API, workers, Kafka, your database and the sink | Free, community |
| [Batch](stacks.md#batch) | Whole archives, once or nightly | Scale plus the batch coordinator and object storage | Free, community |
| [Enterprise](enterprise.md) | Core business flows, regulated data | Scale plus lossless business integration, private LLM, Kubernetes | Talk to us |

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

## Frequently asked questions { #faq }

??? question "Is it really free? Can we use it at work?"

    Yes. Every stack is open source and free for company and commercial use. The license sets no limit on volume or users.

??? question "How do we get support?"

    When you run it yourself, through the docs, [GitHub Discussions](https://github.com/qaechi/qaechi-parser/discussions) and [Issues](https://github.com/qaechi/qaechi-parser/issues). For help with build and operation, or incident response, [contact us](enterprise.md#inquiry).

??? question "When should we get in touch?"

    You can start on your own with Lite. Contact us when one of the cases in [When to contact us](#when-to-contact) comes up. You grow on the same API, without rewriting.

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

