"""Build the link-preview images (og:image).

1. Language cards: takes docs/assets/brand/qaechi-social-preview-1280x640.png, replaces its
   tagline with each language's catchphrase (the highlighted part in brand yellow, like the
   ==mark== on the home page) and writes docs/assets/brand/og/qaechi-og-<code>.png.
2. Blog post cards: for each docs/blog/posts/*.md (and docs/ko/blog/posts/*.md, as og.ko.png), the brand mark, the category, the post title
   and the blog address on the brand background, written to docs/assets/blog/<slug>/og.png. A post
   without `image:` in its front matter gets that line added.

overrides/main.html points og:image at the post's card, else at the language card.

Run on Windows (uses system fonts) after adding a post or changing a title:
    python tools/make_og_images.py            # both
    python tools/make_og_images.py --posts    # post cards only
"""
import argparse
import re
from pathlib import Path

import yaml

from PIL import Image, ImageDraw, ImageFont
from PIL.PngImagePlugin import PngInfo

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "docs/assets/brand/qaechi-social-preview-1280x640.png"
OUT = ROOT / "docs/assets/brand/og"
FONTS = Path("C:/Windows/Fonts")

BG = (16, 20, 24)
TEXT = (214, 219, 224)
MARK = (255, 216, 77)

# Rights notice written into every PNG (same text as the brand SVGs; see docs/brand.md).
RIGHTS = ("Copyright 2026 qaechi Foundation. All rights reserved. qaechi, the qaechi mark and the Kkachi "
          "character are trademarks of qaechi Foundation and are not covered by the Apache-2.0 code license. "
          "Usage rules: https://qaechi.github.io/brand/")


def _rights() -> PngInfo:
    info = PngInfo()
    info.add_text("Copyright", RIGHTS)
    info.add_text("Author", "qaechi Foundation")
    return info

# (code, font file, font index, [(text, highlighted), ...]) - keep in sync with og_title in
# the front matter of docs/<code>/index.md.
TAGLINES = [
    ("en", "seguisb.ttf", 0, [("Evidence-verified", True), (" document extraction engine", False)]),
    ("ko", "malgunbd.ttf", 0, [("근거 검증형", True), (" 문서 추출 엔진", False)]),
    ("ja", "YuGothB.ttc", 0, [("根拠検証型", True), ("ドキュメント抽出エンジン", False)]),
    ("zh", "msyhbd.ttc", 0, [("依据校验型", True), ("文档抽取引擎", False)]),
]

X, Y_CENTER, SIZE = 486, 339, 34


def make_language_cards() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    base = Image.open(SRC).convert("RGB")
    for code, font_file, index, parts in TAGLINES:
        im = base.copy()
        draw = ImageDraw.Draw(im)
        draw.rectangle((470, 312, 1240, 368), fill=BG)  # old tagline
        font = ImageFont.truetype(str(FONTS / font_file), SIZE, index=index)
        x = X
        for text, marked in parts:
            draw.text((x, Y_CENTER), text, font=font, fill=MARK if marked else TEXT, anchor="lm")
            x += draw.textlength(text, font=font)
        path = OUT / f"qaechi-og-{code}.png"
        im.save(path, optimize=True, pnginfo=_rights())
        print(path.relative_to(ROOT), f"tagline ends at x={x:.0f}")


# ---------------------------------------------------------------------------- blog post cards
# (posts folder, card file name, label, address) per blog: English and Korean.
BLOGS = [
    (ROOT / "docs/blog/posts", "og.png", "qaechi Insights", "qaechi.github.io/blog"),
    (ROOT / "docs/ko/blog/posts", "og.ko.png", "qaechi 인사이트", "qaechi.github.io/ko/blog"),
]
POST_OUT = ROOT / "docs/assets/blog"
W, H = 1280, 640
MARK_BOX = (140, 214, 380, 390)          # the mark (with Kkachi) on the social preview image
GREY = (139, 148, 158)
HANGUL = re.compile(r"[ㄱ-ㆎ가-힣]")


def _front_matter(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        raise SystemExit(f"{path.name}: no front matter")
    return yaml.safe_load(m.group(1)) or {}, text


def _font(title: str, size: int) -> ImageFont.FreeTypeFont:
    name = "malgunbd.ttf" if HANGUL.search(title) else "segoeuib.ttf"
    return ImageFont.truetype(str(FONTS / name), size)


def _wrap(draw: ImageDraw.ImageDraw, text: str, font, width: int) -> list[str]:
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=font) <= width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    return lines + [line] if line else lines


def make_post_card(title: str, category: str, out: Path, label_text: str, address: str) -> None:
    base = Image.open(SRC).convert("RGB")
    im = Image.new("RGB", (W, H), BG)
    mark = base.crop(MARK_BOX)
    mark = mark.resize((mark.width * 2 // 3, mark.height * 2 // 3), Image.LANCZOS)
    im.paste(mark, (96, 56))
    draw = ImageDraw.Draw(im)

    label = ImageFont.truetype(str(FONTS / ("malgunbd.ttf" if HANGUL.search(label_text) else "seguisb.ttf")), 30)
    draw.text((96 + mark.width + 28, 56 + mark.height // 2), label_text, font=label, fill=TEXT, anchor="lm")

    # Title: the largest size (64 down to 40) at which it fits in three lines.
    box_w, top = W - 2 * 96, 250
    for size in range(64, 38, -4):
        font = _font(title, size)
        lines = _wrap(draw, title, font, box_w)
        if len(lines) <= 3:
            break
    else:
        lines = lines[:3]
        lines[-1] = lines[-1].rstrip(".,:;") + "…"
    small = ImageFont.truetype(str(FONTS / "seguisb.ttf"), 28)
    if category:
        draw.text((96, top - 24), category.upper(), font=small, fill=MARK, anchor="ls")
    y = top + 12
    for line in lines:
        draw.text((96, y), line, font=font, fill=TEXT, anchor="la")
        y += int(size * 1.22)
    draw.text((96, H - 72), address, font=small, fill=GREY, anchor="ls")

    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, optimize=True, pnginfo=_rights())


def make_post_cards() -> None:
    for posts, card, label_text, address in BLOGS:
        for path in sorted(posts.glob("*.md")):
            meta, text = _front_matter(path)
            slug = meta.get("slug") or path.stem.split("-", 3)[-1]
            title = str(meta.get("title") or slug)
            categories = meta.get("categories") or []
            image = f"assets/blog/{slug}/{card}"
            make_post_card(title, categories[0] if categories else "", ROOT / "docs" / image, label_text, address)
            if "image" not in meta:
                text = re.sub(r"^(slug: .*\r?\n)", rf"\g<1>image: {image}\n", text, count=1, flags=re.M)
                path.write_text(text, encoding="utf-8", newline="")
                print(path.relative_to(ROOT), "front matter: added image:")
            print(f"docs/{image}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Build og:image files.")
    ap.add_argument("--posts", action="store_true", help="blog post cards only")
    args = ap.parse_args()
    if not args.posts:
        make_language_cards()
    make_post_cards()


if __name__ == "__main__":
    main()
