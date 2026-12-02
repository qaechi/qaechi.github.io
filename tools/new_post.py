"""Create a blog post skeleton in docs/blog/posts/.

    python tools/new_post.py "Extract tables from PDF in Python" --category Parsing
    python tools/new_post.py "Title" --category LLM --date 2026-12-17 --slug pdf-tables-python --tags pdf,python

Writes docs/blog/posts/<date>-<slug>.md with the front matter the blog expects (date, slug,
image, title, description, author, category, tags) and the <!-- more --> excerpt marker, then draws
the post's link-preview card with tools/make_og_images.py --posts. The slug is
the URL (/blog/<slug>/): English, lowercase, words joined by hyphens, ideally the search phrase.

A future date schedules the post: the build leaves it out until then (draft_if_future_date in
mkdocs.yml). The date is written as midnight Korean time (2026-12-17T00:00:00+09:00; a bare date
would mean midnight UTC, 09:00 in Korea), and the Pages workflow rebuilds every day at 00:05 KST,
so a post dated D is live a few minutes into D in Korea. `mkdocs serve` shows scheduled posts.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "docs/blog/posts"
# Keep in sync with plugins.blog.categories_allowed in mkdocs.yml.
CATEGORIES = ["LLM", "Parsing", "Engineering", "Benchmarks", "Releases"]
DEFAULT_AUTHOR = "taeyong"
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def slugify(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return re.sub(r"-{2,}", "-", slug)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("title", help="post title (also the H1); put the search phrase in it")
    ap.add_argument("--category", required=True, choices=CATEGORIES)
    ap.add_argument("--slug", help="URL slug (default: from the title)")
    ap.add_argument("--date", help="publish date YYYY-MM-DD (default: today)")
    ap.add_argument("--tags", default="", help="comma-separated, e.g. pdf,python")
    ap.add_argument("--author", default=DEFAULT_AUTHOR, help="id from docs/blog/.authors.yml")
    args = ap.parse_args(argv)

    kst = dt.timezone(dt.timedelta(hours=9))
    date = dt.date.fromisoformat(args.date) if args.date else dt.datetime.now(kst).date()
    slug = args.slug or slugify(args.title)
    if not SLUG.match(slug):
        ap.error(f"slug {slug!r}: use lowercase English words joined by hyphens (pass --slug)")
    taken = [p.name for p in POSTS.glob(f"*-{slug}.md")]
    if taken:
        ap.error(f"slug {slug!r} is already used by {', '.join(taken)}")
    tags = [t.strip() for t in args.tags.split(",") if t.strip()]

    title = args.title.replace('"', '\\"')
    path = POSTS / f"{date.isoformat()}-{slug}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"""---
date:
  created: {date.isoformat()}T00:00:00+09:00
slug: {slug}
image: assets/blog/{slug}/og.png
title: "{title}"
description: "TODO: 120-155 characters for the search result. Lead with the search phrase."
authors: [{args.author}]
categories: [{args.category}]
tags: [{", ".join(tags)}]
---

# {args.title}

TODO: two or three sentences: the problem and what the reader gets. This is the excerpt on /blog/.

<!-- more -->

## TODO: first section
""",
        encoding="utf-8",
        newline="\n",
    )
    print(path.relative_to(ROOT))
    # Link-preview card (docs/assets/blog/<slug>/og.png). Rerun after changing the title.
    cards = subprocess.run([sys.executable, str(ROOT / "tools/make_og_images.py"), "--posts"], check=False)
    if cards.returncode:
        print("Could not draw the og:image card (it needs Windows system fonts);"
              " run `python tools/make_og_images.py --posts` on Windows before publishing.")
    print(f"URL: /blog/{slug}/ (live on {date.isoformat()} 00:05 KST; preview with `mkdocs serve`)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
