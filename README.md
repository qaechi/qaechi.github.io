# qaechi.github.io

Source of <https://qaechi.github.io/>, the qaechi Foundation landing page.

qaechi (pronounced "catchy") builds open-source tools that turn unstructured documents into
evidence-backed data: every value comes with the quote and page it was read from.

## Projects

| Repository | What it is | Status |
|---|---|---|
| [qaechi-parser](https://github.com/qaechi/qaechi-parser) | Evidence-first extraction engine: library, CLI, HTTP service and Kafka worker. Job store on PostgreSQL, MySQL or MongoDB. [Docs](https://qaechi.github.io/qaechi-parser/), [PyPI](https://pypi.org/project/qaechi-parser/) | Released |
| [qaechi-stack](https://github.com/qaechi/qaechi-stack) | Ready-to-run Lite and Scale stacks: Kafka, PostgreSQL, sink, Grafana, Trivy-scanned images and a load test | Lite and Scale available |
| [qaechi-sink](https://github.com/qaechi/qaechi-sink) | Loads finished jobs, values and evidence into PostgreSQL, Supabase, MySQL, MongoDB or a signed webhook | New |
| [qaechi-contracts](https://github.com/qaechi/qaechi-contracts) | Message and API schemas shared by every module: Python models and JSON Schema | New |
| [qaechi-examples](https://github.com/qaechi/qaechi-examples) | Calling the parser from Python, TypeScript, Java and curl | Available |

The site is in English, Korean, Japanese and Simplified Chinese (header language picker), and explains why
qaechi ([Why qaechi](https://qaechi.github.io/why/)) and which modules to run for which needs: [Choose a stack](https://qaechi.github.io/stacks/),
[Modules](https://qaechi.github.io/modules/), [Deploy](https://qaechi.github.io/deploy/) (server
preparation, sizes, databases) and [Enterprise](https://qaechi.github.io/enterprise/).

## Roadmap

| Stage | What ships | Status |
|---|---|---|
| 0. Official release | qaechi-parser on PyPI with signed provenance | Done (2.0.0) |
| A. Observability | OpenTelemetry metrics and traces, Lite stack with Grafana dashboards | Done (2.1.0) |
| B. Scale | Kafka queue mode and worker pool (2.2.0); PostgreSQL, MySQL and MongoDB stores; contracts, sink and load test (B3); then result cache and LLM rate limits (B2) | In progress |
| C. Batch | Batch coordinator, progress and reports, Parquet and pgvector output | Planned |
| D. Enterprise | Transactional outbox for Spring Boot and Python, CDC, Kibana, Helm, Maven Central | Planned |

Every stack pins exact, current releases of its open-source components and fails CI on fixable
HIGH or CRITICAL vulnerabilities (Trivy), with a weekly rescan.

## Develop this site

```bash
pip install -r requirements.txt
mkdocs serve
```

Pushing to `main` deploys the site with `.github/workflows/pages.yml`. The site uses system fonts
only and Mermaid diagrams; `docs/schemas/v1/` mirrors the JSON Schemas of qaechi-contracts.

Languages: English at the root, `docs/ko/`, `docs/ja/`, `docs/zh/` with the same page list. The nav has
one section per language; `overrides/partials/qaechi-language.html` draws the picker next to the
theme toggle and `overrides/partials/tabs.html` shows the current language's pages as tabs. Add a page
in every language and to every nav section. Project documentation lives in
each project's repository.

### Blog

Blog in English at `/blog/` (posts in `docs/blog/posts/`) and Korean at `/ko/blog/` (posts in
`docs/ko/blog/posts/`), two instances of Material's blog plugin sharing `docs/blog/.authors.yml`. It is
the one exception to "same page list in every language": the Japanese and Chinese nav link to the
English blog.

```bash
python tools/new_post.py "Extract tables from PDF in Python" --category Parsing --tags pdf,python
python tools/new_post.py "파이썬으로 PDF 표 추출하기" --ko --slug extract-tables-from-pdf-in-python --category Parsing
```

- URL: `/blog/<slug>/` (no date in the address). The slug is English, lowercase, hyphenated.
- Categories (fixed): LLM, Parsing, Engineering, Benchmarks, Releases. Tags are free (`/blog/tags/`).
- The text above `<!-- more -->` is the excerpt on the list; every post needs it.
- `pin: true` makes a post the featured card at the top of the list.
- A post dated in the future is left out of the build until then; `mkdocs serve` shows it. Dates are
  midnight Korean time (`2026-12-17T00:00:00+09:00`; a bare date means midnight UTC), and
  `pages.yml` rebuilds daily at 00:05 KST, so a scheduled post goes live just after midnight in Korea.
- The section is titled Insights (인사이트) in the menu; the URLs stay `/blog/` and `/ko/blog/`.
- Writing style: the first sentence defines the term; H2s go meaning, the claim (H3s are claim
  sentences), how it differs, how to check, what to do; comparison and situation/action tables; end with "In short".
- Link-preview card per post: `python tools/make_og_images.py --posts` (Windows fonts) writes
  `docs/assets/blog/<slug>/og.png`; run it again after changing a title. `new_post.py` runs it for you.
- SEO: posts carry `BlogPosting` JSON-LD and article Open Graph tags; `/blog/` carries `Blog`. Page 2+,
  archive, category and tag pages are `noindex, follow` and not in the sitemap. Sitemap `lastmod` is the
  post date or the page's last commit (CI checks out full history for this).
- Korean posts: `--ko` with the English post's slug makes its translation, with the same file name,
  which is what pairs them (`hooks/blog_i18n.py`): the pair gets `hreflang` links both ways and the
  language picker switches between them. A Korean post without an English one is fine (no pair;
  `check_posts.py` warns). Korean cards are `og.ko.png`. Write Korean in 합니다체 (BLOG-STYLE.md).
- RSS: `/feed_rss_created.xml` and `/feed_rss_updated.xml` (English), `/ko/feed_rss_created.xml` and
  `/ko/feed_rss_updated.xml` (Korean). Submit both `*_created.xml` feeds to Naver Search Advisor.
- CI (`.github/workflows/pages.yml`, on push, pull request and daily at 00:05 KST):
  `tools/check_posts.py` checks every post (front matter, slug, description length, category, excerpt
  marker, image alt text, card); `tools/blog_stats.py` collects views (GoatCounter public counter) and
  reactions and comments (giscus discussions) into `.cache/blog-stats.json`, which `hooks/blog_stats.py`
  puts on the cards and post meta lines; after the deploy, `tools/indexnow.py` sends the new and
  changed URLs (sitemap diff) to IndexNow (key file `docs/<key>.txt`, key in `extra.indexnow_key`).
  Locally: `GITHUB_TOKEN=$(gh auth token) python tools/blog_stats.py` before `mkdocs serve` shows the numbers.
- Reactions (likes) and comments: giscus, stored in this repo's Discussions (category "Blog comments").
  Views: GoatCounter, no cookies. Both are set under `extra.giscus` / `extra.goatcounter` in
  `mkdocs.yml` and stay off while empty. The meta line under a post's title shows the counts
  (`docs/javascripts/qaechi-post-stats.js`).
