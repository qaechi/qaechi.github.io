"""MkDocs hook: pair English and Korean blog posts for hreflang and the language picker.

A Korean post (docs/ko/blog/posts/<file>.md) with the same file name as an English post
(docs/blog/posts/<file>.md) is its translation. This sets

    config.extra.blog_pairs = {"blog/<slug>/": {"en": "blog/<slug>/", "ko": "ko/blog/<slug>/"}, ...}

with both URLs as keys, plus the two blog indexes. Only posts that are published in this build
count (not draft, date not in the future), so a link never points at a post that is not out yet.
overrides/main.html writes <link rel="alternate" hreflang> from it, and
overrides/partials/qaechi-language.html sends the picker to the translation (or the other blog).
"""
import datetime as dt
import re
from pathlib import Path

import yaml

FRONT = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n", re.S)
DIRS = {"en": ("blog/posts", "blog/"), "ko": ("ko/blog/posts", "ko/blog/")}


def _published(path: Path, now: dt.datetime):
    m = FRONT.match(path.read_text(encoding="utf-8"))
    meta = (yaml.safe_load(m.group(1)) if m else None) or {}
    created = (meta.get("date") or {}).get("created")
    if isinstance(created, dt.date) and not isinstance(created, dt.datetime):
        created = dt.datetime.combine(created, dt.time(), dt.timezone.utc)
    if isinstance(created, dt.datetime) and created.tzinfo is None:
        created = created.replace(tzinfo=dt.timezone.utc)
    if meta.get("draft") or not meta.get("slug") or (created and created > now):
        return None
    return meta["slug"]


def on_config(config):
    docs = Path(config.docs_dir)
    now = dt.datetime.now(dt.timezone.utc)
    by_file: dict[str, dict[str, str]] = {}
    for code, (folder, prefix) in DIRS.items():
        for path in (docs / folder).glob("*.md"):
            slug = _published(path, now)
            if slug:
                by_file.setdefault(path.name, {})[code] = f"{prefix}{slug}/"
    pairs = {"blog/": {"en": "blog/", "ko": "ko/blog/"}, "ko/blog/": {"en": "blog/", "ko": "ko/blog/"}}
    for langs in by_file.values():
        if len(langs) == 2:
            for url in langs.values():
                pairs[url] = langs
    config.extra["blog_pairs"] = pairs
    return config
