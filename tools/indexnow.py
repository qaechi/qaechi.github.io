"""Tell search engines about new and changed pages with IndexNow (Bing, Naver, Yandex, Seznam...).

    python tools/indexnow.py diff  [--old URL] [--new FILE] [--out FILE]   # in the build job
    python tools/indexnow.py submit [--urls FILE] [--dry-run]               # after the deploy

diff compares the sitemap now online (--old, default https://qaechi.github.io/sitemap-pages.xml)
with the one just built (--new, default site/sitemap-pages.xml) and writes the URLs that are new or
whose <lastmod> changed (--out, default site-indexnow.txt; not part of the site). A daily build that
publishes a scheduled post therefore sends just that post and /blog/.

submit POSTs that list to https://api.indexnow.org/indexnow with the key in mkdocs.yml
(extra.indexnow_key), whose key file docs/<key>.txt is served at the site root. Google does not use
IndexNow; it reads the sitemap from Search Console. Failures are printed, not fatal.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
UA = {"User-Agent": "qaechi-site-indexnow"}


class _Loader(yaml.SafeLoader):
    pass


_Loader.add_multi_constructor("tag:yaml.org,2002:python/", lambda loader, suffix, node: None)


def config() -> dict:
    return yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=_Loader)


def parse(xml: bytes) -> dict[str, str]:
    root = ET.fromstring(xml)
    return {u.findtext("s:loc", "", NS).strip(): u.findtext("s:lastmod", "", NS).strip()
            for u in root.findall("s:url", NS)}


def diff(args) -> int:
    new = parse(Path(args.new).read_bytes())
    try:
        with urllib.request.urlopen(urllib.request.Request(args.old, headers=UA), timeout=20) as r:
            old = parse(r.read())
    except (urllib.error.URLError, ET.ParseError) as e:
        print(f"warning: could not read {args.old} ({e}); sending nothing")
        old = new
    changed = [loc for loc, lastmod in new.items() if old.get(loc) != lastmod]
    Path(args.out).write_text("".join(u + "\n" for u in changed), encoding="utf-8")
    print(f"{len(changed)} new or changed of {len(new)} URLs -> {args.out}")
    for u in changed:
        print(" ", u)
    return 0


def submit(args) -> int:
    path = Path(args.urls)
    urls = [u.strip() for u in path.read_text(encoding="utf-8").splitlines() if u.strip()] if path.is_file() else []
    if not urls:
        print("nothing to send")
        return 0
    cfg = config()
    key = cfg["extra"]["indexnow_key"]
    site = cfg["site_url"].rstrip("/")
    if not (ROOT / "docs" / f"{key}.txt").is_file():
        print(f"error: docs/{key}.txt is missing")
        return 1
    body = {"host": site.split("://", 1)[1], "key": key, "keyLocation": f"{site}/{key}.txt", "urlList": urls[:10000]}
    if args.dry_run:
        print(json.dumps(body, indent=2))
        return 0
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(body).encode(),
                                 headers={**UA, "Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: HTTP {r.status} for {len(urls)} URLs")
    except urllib.error.HTTPError as e:
        # 200/202 = accepted; 403 = key file not found yet; 422 = URLs not on this host; 429 = too many
        print(f"warning: IndexNow answered HTTP {e.code}: {e.read()[:200]!r}")
    except urllib.error.URLError as e:
        print(f"warning: IndexNow unreachable: {e}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("diff")
    d.add_argument("--old", default="https://qaechi.github.io/sitemap-pages.xml")
    d.add_argument("--new", default=str(ROOT / "site/sitemap-pages.xml"))
    d.add_argument("--out", default=str(ROOT / "site-indexnow.txt"))
    s = sub.add_parser("submit")
    s.add_argument("--urls", default=str(ROOT / "site-indexnow.txt"))
    s.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    return diff(args) if args.cmd == "diff" else submit(args)


if __name__ == "__main__":
    sys.exit(main())
