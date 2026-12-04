"""MkDocs hook: the right <html lang> on every language section.

The theme builds the whole site with one language (theme.language: en), so Material writes
<html lang="en"> on every page, the Korean, Japanese and Chinese ones too. Search engines (Naver in
particular) and screen readers read that attribute as the page's language. This rewrites it from
the first part of the page URL: /ko/... -> ko, /ja/... -> ja, /zh/... -> zh-Hans (the same values
as extra.languages, which hreflang uses); everything else stays en.
"""
import re

_HTML_LANG = re.compile(r'<html lang="[^"]*"')


def on_post_page(output, page, config):
    langs = {lang["code"]: lang["lang"] for lang in config["extra"].get("languages", [])}
    head = (page.url or "").split("/", 1)[0]
    lang = langs.get(head)
    if not lang or head == "en":
        return output
    return _HTML_LANG.sub(f'<html lang="{lang}"', output, count=1)
