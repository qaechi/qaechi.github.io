"""Collect views, reactions and comments of every published blog post into a JSON file.

    python tools/blog_stats.py                       # writes .cache/blog-stats.json
    GITHUB_TOKEN=... python tools/blog_stats.py      # with reactions and comments

The Pages workflow runs this before `mkdocs build`; hooks/blog_stats.py then puts the numbers on
the /blog/ cards and in each post's meta line, so they show without JavaScript. Nothing is
committed: the file is rebuilt every time (daily by the cron build).

- Views: GoatCounter's public counter, https://<code>.goatcounter.com/counter/<path>.json, the same
  number the post page shows (cached by GoatCounter for up to 4 hours). <code> is extra.goatcounter.
- Reactions and comments: the giscus discussion of each post in the Discussions category
  extra.giscus.category_id, read with the GitHub GraphQL API. giscus titles a discussion with the
  page path ("blog/<slug>/", "ko/blog/<slug>/"). A Korean post that is a translation of an English
  one (same file name) shares the English post's discussion (overrides/partials/comments.html), so
  both get its numbers. Needs GITHUB_TOKEN (in Actions: permissions: discussions: read).

A source that fails is skipped with a warning; the build goes on with what was collected.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
POSTS = {"blog/": ROOT / "docs/blog/posts", "ko/blog/": ROOT / "docs/ko/blog/posts"}
OUT = ROOT / ".cache/blog-stats.json"
FRONT = re.compile(r"^---\r?\n(.*?)\r?\n---\r?\n", re.S)
UA = {"User-Agent": "qaechi-site-blog-stats"}


class _Loader(yaml.SafeLoader):
    pass


_Loader.add_multi_constructor("tag:yaml.org,2002:python/", lambda loader, suffix, node: None)


def extra() -> dict:
    return yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=_Loader).get("extra", {})


def published_posts() -> dict[str, str]:
    """URLs ("blog/<slug>/", "ko/blog/<slug>/") of posts whose date has come, with their file names."""
    now = dt.datetime.now(dt.timezone.utc)
    urls = {}
    for prefix, folder in POSTS.items():
        for path in sorted(folder.glob("*.md")):
            m = FRONT.match(path.read_text(encoding="utf-8"))
            meta = yaml.safe_load(m.group(1)) if m else {}
            created = (meta.get("date") or {}).get("created")
            if isinstance(created, dt.date) and not isinstance(created, dt.datetime):
                created = dt.datetime.combine(created, dt.time(), dt.timezone.utc)
            if isinstance(created, dt.datetime) and created.tzinfo is None:
                created = created.replace(tzinfo=dt.timezone.utc)
            if meta.get("draft") or not meta.get("slug") or (created and created > now):
                continue
            urls[f"{prefix}{meta['slug']}/"] = path.name
    return urls


def threads(posts: dict[str, str]) -> dict[str, str]:
    """The giscus discussion title of each post: its own URL, or for a translated Korean post the
    URL of the English post with the same file name (the same pairing as hooks/blog_i18n.py)."""
    english = {name: url for url, name in posts.items() if url.startswith("blog/")}
    return {url: english.get(name, url) if url.startswith("ko/") else url for url, name in posts.items()}


def get_json(url: str, data: bytes | None = None, headers: dict | None = None):
    req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def views(code: str, urls: list[str]) -> dict[str, int]:
    out = {}
    for url in urls:
        path = urllib.parse.quote("/" + url, safe="")
        try:
            data = get_json(f"https://{code}.goatcounter.com/counter/{path}.json")
            out[url] = int(str(data.get("count", "0")).replace(",", "").replace(" ", "").replace(" ", "") or 0)
        except urllib.error.HTTPError as e:
            if e.code == 404:          # no views yet
                out[url] = 0
            else:
                print(f"warning: views for /{url}: HTTP {e.code}")
        except (urllib.error.URLError, ValueError, TimeoutError) as e:
            print(f"warning: views for /{url}: {e}")
        time.sleep(0.3)                # GoatCounter allows 4 requests a second
    return out


QUERY = """
query($owner: String!, $name: String!, $category: ID!, $after: String) {
  repository(owner: $owner, name: $name) {
    discussions(first: 100, categoryId: $category, after: $after) {
      pageInfo { hasNextPage endCursor }
      nodes { title reactions { totalCount } comments { totalCount } }
    }
  }
}
"""


def discussions(giscus: dict, token: str) -> dict[str, dict[str, int]]:
    owner, name = giscus["repo"].split("/")
    out, after = {}, None
    while True:
        body = json.dumps({"query": QUERY, "variables": {
            "owner": owner, "name": name, "category": giscus["category_id"], "after": after}}).encode()
        data = get_json("https://api.github.com/graphql", body,
                        {"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
        if data.get("errors"):
            raise RuntimeError(data["errors"][0].get("message"))
        page = data["data"]["repository"]["discussions"]
        for node in page["nodes"]:
            key = node["title"].strip("/") + "/"
            out[key] = {"reactions": node["reactions"]["totalCount"], "comments": node["comments"]["totalCount"]}
        if not page["pageInfo"]["hasNextPage"]:
            return out
        after = page["pageInfo"]["endCursor"]


def main() -> int:
    cfg = extra()
    posts = published_posts()
    urls = list(posts)
    thread = threads(posts)
    stats: dict[str, dict[str, int]] = {url: {} for url in urls}

    if cfg.get("goatcounter"):
        for url, n in views(cfg["goatcounter"], urls).items():
            stats[url]["views"] = n

    giscus = cfg.get("giscus") or {}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if giscus.get("category_id") and token:
        try:
            found = discussions(giscus, token)
            for url in urls:
                d = found.get(thread[url], {"reactions": 0, "comments": 0})
                stats[url].update(d)
        except (urllib.error.URLError, RuntimeError, KeyError) as e:
            print(f"warning: reactions and comments: {e}")
    elif giscus.get("category_id"):
        print("warning: no GITHUB_TOKEN, so no reactions and comments")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "collected": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "posts": stats,
    }, indent=2), encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(stats)} posts")
    for url, s in stats.items():
        print(f"  /{url} {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
