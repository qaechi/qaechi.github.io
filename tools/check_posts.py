"""Check every blog post (docs/blog/posts, docs/ko/blog/posts) before the site is built (CI runs this before `mkdocs build`).

    python tools/check_posts.py

Errors (exit 1):
- front matter: date.created, slug, title, description, authors, categories present
- slug: lowercase English words joined by hyphens, unique, and the file name ends with it
- description: 50 to 160 characters (Korean: 30 to 120) for the search result snippet
- categories: from plugins.blog.categories_allowed in mkdocs.yml; authors: in docs/blog/.authors.yml
- the excerpt marker <!-- more --> is present, after the H1
- images in the body have alt text; the card in `image:` exists (tools/make_og_images.py --posts)
Warnings: a Korean post without an English post of the same file name (no translation pair);
title longer than 110 characters (cut in search results and structured data).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
POSTS = DOCS / "blog/posts"
KO_POSTS = DOCS / "ko/blog/posts"
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONT = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", re.S)
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)")
HTML_IMG = re.compile(r"<img\b[^>]*>", re.I)


class _Loader(yaml.SafeLoader):
    """mkdocs.yml uses !!python/name tags; read them as plain strings."""


_Loader.add_multi_constructor("tag:yaml.org,2002:python/", lambda loader, suffix, node: None)


def allowed_categories() -> list[str]:
    config = yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=_Loader)
    for plugin in config.get("plugins", []):
        if isinstance(plugin, dict) and "blog" in plugin:
            return list(plugin["blog"].get("categories_allowed") or [])
    return []


def main() -> int:
    categories = allowed_categories()
    authors = (yaml.safe_load((DOCS / "blog/.authors.yml").read_text(encoding="utf-8")) or {}).get("authors", {})
    errors: list[str] = []
    warnings: list[str] = []
    slugs: dict[str, str] = {}

    english = {p.name for p in POSTS.glob("*.md")}
    posts = sorted(POSTS.glob("*.md")) + sorted(KO_POSTS.glob("*.md"))
    slugs_ko: dict[str, str] = {}
    for path in posts:
        ko = path.parent == KO_POSTS
        name = ("ko/" if ko else "") + path.name
        m = FRONT.match(path.read_text(encoding="utf-8"))
        if not m:
            errors.append(f"{name}: no front matter")
            continue
        meta, body = yaml.safe_load(m.group(1)) or {}, m.group(2)

        def err(msg: str) -> None:
            errors.append(f"{name}: {msg}")

        for key in ("slug", "title", "description", "authors", "categories"):
            if not meta.get(key):
                err(f"front matter `{key}` is missing")
        date = meta.get("date")
        if not (isinstance(date, dict) and date.get("created")):
            err("front matter `date.created` is missing")

        slug = str(meta.get("slug") or "")
        if slug:
            if not SLUG.match(slug):
                err(f"slug {slug!r}: use lowercase English words joined by hyphens")
            if not path.stem.endswith(slug):
                err(f"file name should end with the slug ({slug}.md)")
            seen = slugs_ko if ko else slugs
            if slug in seen:
                err(f"slug {slug!r} is also used by {seen[slug]}")
            seen[slug] = name
            if ko and path.name not in english:
                warnings.append(f"{name}: no English post with this file name, so it has no translation pair")

        desc = str(meta.get("description") or "")
        low, high = (30, 120) if ko else (50, 160)   # Korean snippets are shorter in characters
        if desc and not low <= len(desc) <= high:
            err(f"description is {len(desc)} characters; keep it between {low} and {high}")
        if desc.startswith("TODO"):
            err("description is still the TODO placeholder")

        title = str(meta.get("title") or "")
        if len(title) > 110:
            warnings.append(f"{name}: title is {len(title)} characters; search results cut it after about 60")

        for c in meta.get("categories") or []:
            if c not in categories:
                err(f"category {c!r} is not one of {', '.join(categories)}")
        for a in meta.get("authors") or []:
            if a not in authors:
                err(f"author {a!r} is not in docs/blog/.authors.yml")

        if "<!-- more -->" not in body:
            err("no <!-- more --> after the opening paragraph (the excerpt on /blog/)")
        elif body.find("<!-- more -->") < body.find("\n# "):
            err("<!-- more --> comes before the H1")

        for alt, src in IMAGE.findall(body):
            if not alt.strip():
                err(f"image {src} has no alt text")
        for tag in HTML_IMG.findall(body):
            if not re.search(r'\balt="[^"]+"', tag):
                err(f"<img> without alt text: {tag[:60]}")

        image = meta.get("image")
        if image and not (DOCS / image).is_file():
            err(f"card {image} does not exist; run python tools/make_og_images.py --posts")

    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("error:", e)
    print(f"{len(posts)} posts checked, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
