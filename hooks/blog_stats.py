"""MkDocs hook: put the blog numbers collected by tools/blog_stats.py into the templates.

Reads .cache/blog-stats.json (not committed; CI writes it before the build) into
config.extra.blog_stats = {"blog/<slug>/": {"views": n, "reactions": n, "comments": n}}.
overrides/partials/post.html shows them on the /blog/ cards and overrides/blog-post.html in the
post's meta line (where javascripts/qaechi-post-stats.js later replaces them with live numbers).
Without the file the pages simply show no numbers.
"""
import json
import logging
from pathlib import Path

log = logging.getLogger("mkdocs.hooks.blog_stats")


def on_config(config):
    path = Path(config.config_file_path).parent / ".cache/blog-stats.json"
    stats = {}
    if path.is_file():
        try:
            stats = json.loads(path.read_text(encoding="utf-8")).get("posts", {})
        except (OSError, ValueError) as e:
            log.info(f"blog stats: {path} unreadable ({e}); no numbers on the blog")
    config.extra["blog_stats"] = stats
    return config
