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

## Open source to start. Enterprise support as you scale. { #plans }

<div class="qaechi-pricing" markdown="0">
<p class="qp-sub">Every stack speaks the same API. Your code stays the same; <mark>only the scale changes</mark>.</p>
<div class="qp-groups" aria-hidden="true"><div class="qp-group"><span class="qp-tag"><span>license</span><span>Free</span><span>Apache-2.0</span></span></div><div class="qp-group"><span class="qp-tag qp-tag--blue"><span>support</span><span>Contact us</span></span></div></div>
<div class="qp-cards" role="radiogroup" aria-label="Choose a stack">
<article class="qp-card" role="radio" aria-checked="false" aria-label="Library" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Library</h3><p class="qp-for">One Python application</p><div class="qp-price">Free</div><div class="qp-psub qp-psub--code">pip install</div><a class="qp-btn" href="stacks/#library">How to install</a><dl class="qp-facts"><div><dt>Volume</dt><dd>Per request</dd></div><div><dt>Servers</dt><dd>Your existing app server</dd></div></dl><p class="qp-inc">Includes</p><ul class="qp-feat"><li>A source quote and page for every value</li><li>Runs inside your application process</li><li>Optional LLM extraction (llm extra)</li></ul></article>
<article class="qp-card is-pick" role="radio" aria-checked="true" aria-label="Lite" tabindex="0" data-default><span class="qp-badge">Start here</span><span class="qp-radio" aria-hidden="true"></span><h3>Lite</h3><p class="qp-for">A team, a PoC, internal tools</p><div class="qp-price">Free</div><div class="qp-psub qp-psub--code">stacks/lite</div><a class="qp-btn" href="start/">Quick start</a><dl class="qp-facts"><div><dt>Volume</dt><dd>Up to thousands a day</dd></div><div><dt>Servers</dt><dd>1 small server</dd></div></dl><p class="qp-inc">Everything in Library, plus</p><ul class="qp-feat"><li>HTTP API for any language</li><li>Jobs run in the background</li><li>Grafana dashboards (throughput, p95 latency, grounding rate)</li><li>PostgreSQL, MySQL or MongoDB storage (optional)</li></ul></article>
<article class="qp-card" role="radio" aria-checked="false" aria-label="Scale" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Scale</h3><p class="qp-for">Many systems, steady high volume</p><div class="qp-price">Free</div><div class="qp-psub qp-psub--code">stacks/scale</div><a class="qp-btn" href="stacks/#scale">See the setup</a><dl class="qp-facts"><div><dt>Volume</dt><dd>Tens of thousands a day and more</dd></div><div><dt>Servers</dt><dd>1 large server, or several by role</dd></div></dl><p class="qp-inc">Everything in Lite, plus</p><ul class="qp-feat"><li>Parallel workers on Kafka</li><li>qaechi-sink loads results into your database</li><li>Idempotency, retries, dead-letter</li><li>Grounding vectors in pgvector (optional)</li></ul></article>
<article class="qp-card" role="radio" aria-checked="false" aria-label="Batch" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Batch</h3><p class="qp-for">Bulk or nightly loads</p><div class="qp-price">Free</div><div class="qp-psub qp-psub--code">qaechi-batch</div><a class="qp-btn" href="stacks/#batch">See the setup</a><dl class="qp-facts"><div><dt>Volume</dt><dd>Hundreds of thousands per run</dd></div><div><dt>Servers</dt><dd>Several, for the run only</dd></div></dl><p class="qp-inc">Everything in Scale, plus</p><ul class="qp-feat"><li>Submit a manifest or a folder</li><li>Backpressure and retries by error code</li><li>Incremental runs, retry only the failures</li><li>Run reports in JSON, CSV and HTML</li></ul></article>
<article class="qp-card qp-card--ent" role="radio" aria-checked="false" aria-label="Enterprise" tabindex="-1"><span class="qp-radio" aria-hidden="true"></span><h3>Enterprise</h3><p class="qp-for">Core business processes</p><div class="qp-price">Custom</div><div class="qp-psub">Design to operation</div><a class="qp-btn" href="enterprise/#inquiry">Contact us</a><dl class="qp-facts"><div><dt>Volume</dt><dd>Unlimited</dd></div><div><dt>Servers</dt><dd>Your platform</dd></div></dl><p class="qp-inc">On top of Scale</p><ul class="qp-feat"><li>Lossless requests tied to business transactions</li><li>Air-gapped networks, private LLMs, image mirrors</li><li>Kubernetes with Helm, worker autoscaling</li><li>ERP, EDMS and RAG platform integration</li><li>Capacity sizing on your real documents</li><li>Architecture and security review, incident response</li></ul></article>
</div>
<div class="qp-foot"><a class="qp-link" href="stacks/#requirements">See minimum specs and server placement</a></div>
<button type="button" class="qp-toggle" aria-expanded="true" aria-controls="qp-compare">Compare all stacks</button>
<div class="qp-tablewrap" id="qp-compare"><table class="qp-table">
<thead><tr><th></th><th data-col="0"><span class="qp-n">Library</span><span class="qp-p">Free</span><a href="stacks/#library">How to install</a></th><th data-col="1"><span class="qp-n">Lite</span><span class="qp-p">Free</span><a href="start/">Quick start</a></th><th data-col="2"><span class="qp-n">Scale</span><span class="qp-p">Free</span><a href="stacks/#scale">See the setup</a></th><th data-col="3"><span class="qp-n">Batch</span><span class="qp-p">Free</span><a href="stacks/#batch">See the setup</a></th><th data-col="4" class="qp-ent"><span class="qp-n">Enterprise</span><span class="qp-p">Custom</span><a href="enterprise/#inquiry">Contact us</a></th></tr></thead><tbody>
<tr class="qp-grp"><th colspan="6">Overview</th></tr>
<tr><th>Best for</th><td data-col="0">One Python application</td><td data-col="1">A team, a PoC, internal tools</td><td data-col="2">Many systems, steady high volume</td><td data-col="3">Bulk or nightly loads</td><td data-col="4" class="qp-ent">Core business processes</td></tr>
<tr><th>Volume</th><td data-col="0">Per request</td><td data-col="1">Up to thousands a day</td><td data-col="2">Tens of thousands a day and more</td><td data-col="3">Hundreds of thousands per run</td><td data-col="4" class="qp-ent">Unlimited</td></tr>
<tr><th>Servers</th><td data-col="0">Your existing app server</td><td data-col="1">1 small server</td><td data-col="2">1 large server, or several by role</td><td data-col="3">Several, for the run only</td><td data-col="4" class="qp-ent">Your platform</td></tr>
<tr class="qp-grp"><th colspan="6">Features</th></tr>
<tr><th>Source quote and page</th><td data-col="0"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
<tr><th>HTTP API</th><td data-col="0"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
<tr><th>Dashboards</th><td data-col="0"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
<tr><th>Results stored in a database</th><td data-col="0"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="1">Optional</td><td data-col="2"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
<tr><th>Parallel workers on Kafka</th><td data-col="0"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
<tr><th>Automatic loading into your database (sink)</th><td data-col="0"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
<tr><th>Bulk runs and reports</th><td data-col="0"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="2">Optional</td><td data-col="3"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
<tr><th>Lossless business transactions</th><td data-col="0"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
<tr class="qp-grp"><th colspan="6">Minimum specs <small>(recommended in brackets)</small></th></tr>
<tr><th>Containers</th><td data-col="0">Not needed</td><td data-col="1">Docker 27+, Compose v2</td><td data-col="2">Compose v2 or Kubernetes 1.30+</td><td data-col="3">Docker or Kubernetes 1.30+</td><td data-col="4" class="qp-ent">Kubernetes 1.30+</td></tr>
<tr><th>CPU</th><td data-col="0">1 vCPU (2)</td><td data-col="1">2 vCPU (4)</td><td data-col="2">One host: 4 vCPU (8)</td><td data-col="3">Per component</td><td data-col="4" class="qp-ent">Per component</td></tr>
<tr><th>Memory</th><td data-col="0">1 GB (2)</td><td data-col="1">4 GB (8)</td><td data-col="2">One host: 8 GB (16)</td><td data-col="3">Per component</td><td data-col="4" class="qp-ent">Per component</td></tr>
<tr class="qp-grp"><th colspan="6">Support</th></tr>
<tr><th>Docs, GitHub Discussions</th><td data-col="0"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="1"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="2"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="3"><span class="qp-yes" role="img" aria-label="included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
<tr><th>Capacity sizing on your documents</th><td data-col="0"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
<tr><th>Technical support and incident response</th><td data-col="0"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="1"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="2"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="3"><span class="qp-no" role="img" aria-label="not included"></span></td><td data-col="4" class="qp-ent"><span class="qp-yes" role="img" aria-label="included"></span></td></tr>
</tbody></table></div>
<div class="qp-faq"><div><h4>Can we use it at work for free?</h4><p>Yes. Every stack from Library to Batch is Apache-2.0 open source, and company use and high volume cost nothing.</p></div><div><h4>Do we change code when moving up a stack?</h4><p>No. Every stack uses the same API and message contracts (qaechi-contracts), so your code stays the same.</p></div><div><h4>What should an enterprise inquiry include?</h4><p>Tell us your document types, volume and environment, and our first reply proposes a setup and a schedule.</p></div></div>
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

-   **qaechi-security**

    ---

    Finds ID numbers, card numbers and secrets in Korean and English text, to cover them before
    storing or to keep them out of a model call. No dependencies, no network calls.

    [GitHub](https://github.com/qaechi/qaechi-security)
    [PyPI](https://pypi.org/project/qaechi-security/)

-   **qaechi-eval**

    ---

    Scores extraction on your own documents against an answer sheet, and shows which fields
    changed after you switch the model. A model judge for single values is experimental.

    [GitHub](https://github.com/qaechi/qaechi-eval)
    [PyPI](https://pypi.org/project/qaechi-eval/)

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

