# qaechi.github.io

Source of <https://qaechi.github.io/>, the Qaechi Foundation landing page.

Qaechi (pronounced "catchy") builds open-source tools that turn unstructured documents into
evidence-backed data: every value comes with the quote and page it was read from.

## Projects

| Repository | What it is | Status |
|---|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | Evidence-first extraction engine. Library, CLI and HTTP service. [Docs](https://qaechi.github.io/qaechi-parser/), [PyPI](https://pypi.org/project/qaechi-parser/) | Released |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples) | Calling the parser from Python, TypeScript, Java and curl | Available |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack) | Ready-to-run stacks. Lite: one parser service with VictoriaMetrics, Tempo and Grafana. Scale: Kafka, a pool of workers and PostgreSQL | Lite and Scale available |

## Roadmap

| Stage | What ships | Status |
|---|---|---|
| 0. Official release | qaechi-parser on PyPI with signed provenance | Done (2.0.0) |
| A. Observability | OpenTelemetry metrics and traces, Lite stack with Grafana dashboards | Done (2.1.0) |
| B. Scale | B1: Kafka queue mode, worker pool, PostgreSQL store, Scale stack (2.2.0). B2: result cache, LLM rate limits. B3: contracts, result sink, throughput benchmarks | In progress (B1) |
| C. Batch | Batch coordinator, progress and reports, Parquet and pgvector output | Planned |
| D. Enterprise | Transactional outbox for Spring Boot and Python, CDC, Kibana, Helm, Maven Central | Planned |

Every stack pins exact, current releases of its open-source components and fails CI on fixable
HIGH or CRITICAL vulnerabilities (Trivy), with a weekly rescan.

## Develop this site

```bash
pip install -r requirements.txt
mkdocs serve
```

Pushing to `main` deploys the site with `.github/workflows/pages.yml`. Project documentation lives in
each project's repository.
