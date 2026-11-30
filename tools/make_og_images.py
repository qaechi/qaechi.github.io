"""Build the per-language link-preview images (og:image) from the brand social preview.

Takes docs/assets/brand/qaechi-social-preview-1280x640.png, replaces its tagline with each
language's catchphrase (the highlighted part in brand yellow, like the ==mark== on the home
page) and writes docs/assets/brand/og/qaechi-og-<code>.png. overrides/main.html points
og:image at these files.

Run on Windows (uses system fonts): python tools/make_og_images.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "docs/assets/brand/qaechi-social-preview-1280x640.png"
OUT = ROOT / "docs/assets/brand/og"
FONTS = Path("C:/Windows/Fonts")

BG = (16, 20, 24)
TEXT = (214, 219, 224)
MARK = (255, 216, 77)

# (code, font file, font index, [(text, highlighted), ...]) - keep in sync with og_title in
# the front matter of docs/<code>/index.md.
TAGLINES = [
    ("en", "seguisb.ttf", 0, [("Evidence-verified", True), (" document extraction engine", False)]),
    ("ko", "malgunbd.ttf", 0, [("근거 검증형", True), (" 문서 추출 엔진", False)]),
    ("ja", "YuGothB.ttc", 0, [("根拠検証型", True), ("ドキュメント抽出エンジン", False)]),
    ("zh", "msyhbd.ttc", 0, [("依据校验型", True), ("文档抽取引擎", False)]),
]

X, Y_CENTER, SIZE = 486, 339, 34


def main() -> None:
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
        im.save(path, optimize=True)
        print(path.relative_to(ROOT), f"tagline ends at x={x:.0f}")


if __name__ == "__main__":
    main()
