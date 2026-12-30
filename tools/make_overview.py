"""Build the one-page qaechi overview diagram for every site language.

Writes docs/assets/concept/qaechi-overview-<lang>.svg. Same layout for every language; only
the strings in TEXT differ. Keep it a flow: short labels, no sub-lines, and do not name how
extraction works inside (no route names): it is "extract", then "evidence check".
The evaluator model is outside qaechi and grades the evidence; its caption says it can be a free
local model or a paid one (no product names); qaechi-sink writes to
your DB and, with pgvector, to the RAG index (evidence vectors); qaechi-batch feeds
whole archives, and web pages it crawls, into the same Kafka topic and writes a report per run. Above the evaluator
model a pill says ID numbers can be masked before text goes to a model (qaechi-security, an option; its
module also sits in the footer, next to qaechi-eval, which scores results and is not in the flow). qaechi modules have a
brand-yellow border; everything else (documents, apps, Kafka, RAG, databases) is grey with a
common symbol.

It also writes the five stack cards (qaechi-stack-<stack>-<lang>.svg, see CARDS below) and the
block between <!-- overview:start --> and <!-- overview:end --> in each home page: the home page
shows the cards as a coverflow (javascripts/qaechi-overview.js), not the overview itself. The
overview stays the one still picture of everything (READMEs, the PNGs). Its animation hooks
(no longer used on the site, kept so an inlined copy can still be animated):
  .ov-n  a node, --i = its step in the flow (reveal order); its inner .ov-b takes hover
  .ov-f  a flow line (pathLength 1, drawn in at step --i); .ov-beam (+ .ov-beam-tail) a light
         running along it now and then
  .ov-ring  a light running around the evidence check's border
  .ov-fill  parts of the JSON card that fill in one by one (--i); .ov-hl the highlighted row
The SVG's own animation, which runs inside <img> too (CSS plus SMIL, every CYCLE seconds):
  .chip  the format chips under "unstructured" light up one by one; .chip-more ("+ more", dashed)
         says the list goes on
  .ocr   the scans and images row, its scanner icon with a .beam moving up and down and a white
         .glint running along the beam
  .fl    dotted streams moving along the main lines, .pk a light particle riding each line
  prefers-reduced-motion: no particles or glint, and the chips, beam and streams stand still.
All selectors are scoped to svg.qov, so inlining does not restyle the rest of the page.
One font throughout: the site's system stack, module names included (the "mono" class on some
labels only marks them as code names; it no longer changes the font). The title mark is the
current qaechi mark for dark backgrounds, with the magpie.
Run: python tools/make_overview.py
"""
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/assets/concept"

TEXT = {
    "en": dict(
        title_rest=" — ", title_hl="Evidence-verified", title_tail=" document extraction engine",
        structured="Structured", unstructured="Unstructured", apps="Your apps",
        extract="Extract", check="Evidence check", yes="yes", no="no", review="Admin review",
        rag="RAG index", db="Your DB", evaluator="Evaluator model", evaluator_note="Free local or paid", archive="Archive", web="Web pages", lake="Data lake", report="Report", scan="Scans, images", more_formats="+ more", mask="Option: mask ID numbers",
    ),
    "ko": dict(
        title_rest=" — ", title_hl="근거 검증형", title_tail=" 문서 추출 엔진",
        structured="정형 문서", unstructured="비정형 문서", apps="업무 앱",
        extract="추출", check="근거 검증", yes="예", no="아니오", review="관리자 검토",
        rag="RAG 인덱스", db="업무 DB", evaluator="평가 모델", evaluator_note="로컬 무료 또는 유료", archive="문서 보관소", web="웹 페이지", lake="데이터 레이크", report="리포트", scan="스캔 문서, 이미지", more_formats="외 다수", mask="선택: 식별 번호 가림",
    ),
    "ja": dict(
        title_rest=" — ", title_hl="根拠検証型", title_tail="ドキュメント抽出エンジン",
        structured="定型文書", unstructured="非定型文書", apps="業務アプリ",
        extract="抽出", check="根拠チェック", yes="はい", no="いいえ", review="管理者確認",
        rag="RAG 索引", db="業務 DB", evaluator="評価モデル", evaluator_note="ローカル無料または有料", archive="アーカイブ", web="Web ページ", lake="データレイク", report="レポート", scan="スキャン、画像", more_formats="ほか", mask="任意: 識別番号を隠す",
    ),
    "zh": dict(
        title_rest=" — ", title_hl="依据校验型", title_tail="文档抽取引擎",
        structured="结构化文档", unstructured="非结构化文档", apps="业务应用",
        extract="抽取", check="依据校验", yes="是", no="否", review="管理员复核",
        rag="RAG 索引", db="业务数据库", evaluator="评估模型", evaluator_note="本地免费或付费", archive="文档归档", web="网页", lake="数据湖", report="报告", scan="扫描件、图片", more_formats="等", mask="可选：隐藏证件号码",
    ),
}

W, H = 1090, 680
# In the footer after qaechi-security. The Enterprise card has its "and more" pill there instead.
EVAL_PILL = ('<rect class="mod" x="482" y="630" width="112" height="30" rx="8" style="stroke-width:1.5"/>'
             '<text class="mono" x="538" y="645" text-anchor="middle" dominant-baseline="central" style="font-size:13px">qaechi-eval</text>')
GREY = "#8b96a3"

# 28x28 symbols, drawn at the origin.
ICONS = {
    "doc": f'<rect x="4" y="1" width="20" height="26" rx="3" fill="none" stroke="{GREY}" stroke-width="2"/>'
           f'<path d="M8,8 h12 M8,13 h12 M8,18 h8" stroke="{GREY}" stroke-width="2" stroke-linecap="round"/>',
    "doc2": f'<rect x="4" y="1" width="20" height="26" rx="3" fill="none" stroke="{GREY}" stroke-width="2"/>'
            f'<path d="M8,8 h7 M8,13 h12 M8,18 h5 M15,18 h5" stroke="{GREY}" stroke-width="2" stroke-linecap="round"/>',
    "app": f'<rect x="1" y="3" width="26" height="18" rx="3" fill="none" stroke="{GREY}" stroke-width="2"/>'
           f'<path d="M9,26 h10 M14,21 v5" stroke="{GREY}" stroke-width="2" stroke-linecap="round"/>',
    # Kafka-style broker graph
    "kafka": f'<g fill="none" stroke="{GREY}" stroke-width="2"><path d="M9,6 V22 M9,14 L20,8 M9,14 L20,20"/>'
             f'<circle cx="9" cy="4" r="3"/><circle cx="9" cy="14" r="3.4"/><circle cx="9" cy="24" r="3"/>'
             f'<circle cx="22" cy="7" r="3"/><circle cx="22" cy="21" r="3"/></g>',
    "db": f'<g fill="none" stroke="{GREY}" stroke-width="2"><ellipse cx="14" cy="5" rx="11" ry="4"/>'
          f'<path d="M3,5 V23 A11,4 0 0 0 25,23 V5 M3,14 A11,4 0 0 0 25,14"/></g>',
    # vector search: points and a lens
    "rag": f'<g fill="{GREY}"><circle cx="5" cy="6" r="2.2"/><circle cx="13" cy="3" r="2.2"/><circle cx="4" cy="15" r="2.2"/>'
           f'<circle cx="21" cy="5" r="2.2"/></g><g fill="none" stroke="{GREY}" stroke-width="2.2">'
           f'<circle cx="15" cy="15" r="6.5"/><path d="M20,20 L26,26" stroke-linecap="round"/></g>',
    # a model chip
    "model": f'<g fill="none" stroke="{GREY}" stroke-width="2"><rect x="6" y="6" width="16" height="16" rx="3"/>'
             f'<path d="M10,2 V6 M18,2 V6 M10,22 V26 M18,22 V26 M2,10 H6 M2,18 H6 M22,10 H26 M22,18 H26"/></g>'
             f'<path d="M14,9 L15.6,12.4 L19,14 L15.6,15.6 L14,19 L12.4,15.6 L9,14 L12.4,12.4 Z" fill="{GREY}"/>',
    # columnar files
    "lake": f'<g fill="none" stroke="{GREY}" stroke-width="2"><rect x="2" y="3" width="24" height="22" rx="3"/>'
            f'<path d="M10,3 V25 M18,3 V25"/></g><g fill="{GREY}"><rect x="4.5" y="7" width="3" height="3"/>'
            f'<rect x="12.5" y="12" width="3" height="3"/><rect x="20.5" y="17" width="3" height="3"/></g>',
    # a globe: web pages
    "web": f'<g fill="none" stroke="{GREY}" stroke-width="2"><circle cx="14" cy="14" r="11"/>'
           f'<ellipse cx="14" cy="14" rx="4.6" ry="11"/><path d="M3,14 H25 M5.5,8 H22.5 M5.5,20 H22.5"/></g>',
    "admin": f'<g fill="none" stroke="{GREY}" stroke-width="2"><circle cx="14" cy="8" r="5"/>'
             f'<path d="M4,26 C4,19 9,16 14,16 C19,16 24,19 24,26"/></g>',
}


def node(i, x, y, w, h, label, kind="ext", icon=None, tcls="h", mono=False, extra=""):
    """kind: ext (grey, not ours), mod (a qaechi module, yellow border), dash."""
    cls = {"ext": "box", "mod": "mod", "dash": "dash"}[kind] + extra
    font = " mono" if mono else ""
    parts = [f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/>']
    if icon:
        parts.append(f'<g transform="translate({x + 16},{y + h / 2 - 14:g})">{ICONS[icon]}</g>')
        parts.append(f'<text class="{tcls}{font}" x="{x + 56}" y="{y + h / 2:g}" dominant-baseline="central">{label}</text>')
    else:
        parts.append(f'<text class="{tcls}{font}" x="{x + w / 2:g}" y="{y + h / 2:g}" text-anchor="middle" dominant-baseline="central">{label}</text>')
    return f'<g class="ov-n" style="--i:{i}"><g class="ov-b">{"".join(parts)}</g></g>'


def path_length(d):
    """Length in px of a path made of absolute M, L and C commands (the beams need it)."""
    nums = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", d)]
    cmds = re.findall(r"[MLC]", d)
    x = y = 0.0
    total, k = 0.0, 0
    for c in cmds:
        if c == "M":
            x, y = nums[k:k + 2]
            k += 2
        elif c == "L":
            nx, ny = nums[k:k + 2]
            total += math.hypot(nx - x, ny - y)
            x, y, k = nx, ny, k + 2
        else:
            x1, y1, x2, y2, x3, y3 = nums[k:k + 6]
            px, py = x, y
            for n in range(1, 65):
                t = n / 64
                u = 1 - t
                qx = u**3 * x + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t**3 * x3
                qy = u**3 * y + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t**3 * y3
                total += math.hypot(qx - px, qy - py)
                px, py = qx, qy
            x, y, k = x3, y3, k + 6
    return round(total, 1)


def flow(i, d, gold=False):
    c = "gl" if gold else "ln"
    m = "qov-ay" if gold else "qov-ah"
    # ov-beam: a short light with a fading tail that runs along the line now and then (page CSS).
    # No pathLength: the light is a fixed number of px, and --len is the line's length in px.
    g = " ov-beam--gold" if gold else ""
    beam = f'style="--i:{i};--len:{path_length(d)}px" d="{d}"'
    return (f'<path class="{c} ov-f" style="--i:{i}" d="{d}" pathLength="1" marker-end="url(#{m})"/>'
            f'<path class="ov-beam ov-beam-tail{g}" {beam}/><path class="ov-beam{g}" {beam}/>')


# One loop for everything that moves: the format chips light up in turn, then a light runs along
# every line from left to right, so a document is seen going in, through the evidence check and
# out to the destinations. In an <img> only CSS and SMIL run (no script); visitors who ask for
# less motion get the still picture.
CYCLE = 5
# The last chip (TEXT more_formats, "+ more") says the list goes on: more formats than fit here.
FORMATS = [["PDF", "DOCX", "HWPX", "PPTX"], ["HTML", "XLSX", "CSV", None]]
# a scanner's frame, its light moving up and down (.beam) with a white glint running along it (.glint), 16 x 16
SCAN_ICON = (f'<path d="M1,5 V2 A1,1 0 0 1 2,1 H5 M11,1 H14 A1,1 0 0 1 15,2 V5 M15,11 V14 A1,1 0 0 1 14,15 H11 '
             f'M5,15 H2 A1,1 0 0 1 1,14 V11" fill="none" stroke="#c9d0d8" stroke-width="1.6" stroke-linecap="round"/>'
             f'<g class="beam"><line class="beam-l" x1="3.5" y1="2.5" x2="12.5" y2="2.5"/>'
             f'<line class="glint" pathLength="10" x1="3.5" y1="2.5" x2="12.5" y2="2.5"/></g>')


def inputs(t: dict) -> str:
    """Under the documents: the formats as chips, and scans as their own row read by OCR."""
    out, delay = [], 0.0
    for r, row in enumerate(FORMATS):
        x, y = 40.0, 328 + r * 25
        for f in row:
            w = (178 - 15) / 4  # a grid: every chip the same width
            more = f is None
            f = t["more_formats"] if more else f
            cls = "chip chip-more" if more else "chip"
            out.append(f'<rect class="{cls}" x="{x:.1f}" y="{y}" width="{w:.2f}" height="20" rx="10" style="animation-delay:{delay:.2f}s"/>'
                       f'<text class="chip-t" x="{x + w / 2:.1f}" y="{y + 10.5:g}" text-anchor="middle" dominant-baseline="central"'
                       f'{" style=\"fill:#8b96a3;letter-spacing:0;font-size:9px\"" if more else ""}>{f}</text>')
            x += w + 5
            delay += 0.08
    y = 380
    out.append(f'<rect class="ocr" x="40" y="{y}" width="178" height="28" rx="14"/>'
               f'<g transform="translate(51,{y + 6})">{SCAN_ICON}</g>'
               f'<text class="ocr-t" x="75" y="{y + 14.5}" dominant-baseline="central">{t["scan"]} (OCR)</text>')
    return "".join(out)


# a padlock, 12 x 16
LOCK = ('<rect x="0" y="6" width="12" height="9" rx="2" fill="#ffd84d"/>'
        '<path d="M2.5,6 V4.5 A3.5,3.5 0 0 1 9.5,4.5 V6" fill="none" stroke="#ffd84d" stroke-width="1.8"/>')


def mask_pill(t: dict) -> str:
    """Above the evaluator model: ID numbers can be replaced before text goes to a model."""
    w = round(text_w(t["mask"], 12, True) + 46)
    x = 752 - w / 2
    return (f'<rect class="ocr" x="{x:g}" y="318" width="{w}" height="26" rx="13"/>'
            f'<g transform="translate({x + 13:g},323)">{LOCK}</g>'
            f'<text class="ocr-t" x="{x + 33:g}" y="331.5" dominant-baseline="central">{t["mask"]}</text>')


def particle(d: str, kind: str) -> str:
    """A light that runs along one line once per CYCLE, later the further right the line starts."""
    length = path_length(d)
    x0 = float(re.findall(r"-?\d+(?:\.\d+)?", d)[0])
    begin = round(0.6 + x0 / W * 2.2, 2)
    run = min(max(length / 140, 0.45), 1.6) / CYCLE
    fade = min(0.02, run / 4)
    timing = f'dur="{CYCLE}s" begin="{begin}s" repeatCount="indefinite"'
    return (f'<g class="pk pk-{kind}" opacity="0"><circle r="10" opacity=".18"/><circle r="6" opacity=".3"/><circle r="3.6"/>'
            f'<animateMotion {timing} path="{d}" keyPoints="0;1;1" keyTimes="0;{run:.3f};1" calcMode="linear"/>'
            f'<animate attributeName="opacity" {timing} values="0;1;1;0;0" '
            f'keyTimes="0;{fade:.3f};{run - fade:.3f};{run:.3f};1"/></g>')


def svg(lang: str, t: dict) -> str:
    title = f"qaechi{t['title_rest']}{t['title_hl']}{t['title_tail']}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" class="qov" viewBox="0 0 {W} {H}" width="{W}" height="{H}" lang="{lang}" role="img" aria-labelledby="qov-t-{lang}">
  <title id="qov-t-{lang}">{title}</title>
  <!-- Generated by tools/make_overview.py: edit TEXT there, not this file. -->
  <defs>
    <marker id="qov-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{GREY}"/></marker>
    <marker id="qov-ay" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ffd84d"/></marker>
    <style>
      svg.qov text {{ font-family: "Helvetica Neue", Helvetica, Arial, "Apple SD Gothic Neo", "Malgun Gothic", "Noto Sans KR",
        "Hiragino Sans", "Yu Gothic", "PingFang SC", "Microsoft YaHei", sans-serif; fill: #e8ebef; }}
      svg.qov .h  {{ font-size: 18px; font-weight: 700; }}
      svg.qov .hy {{ font-size: 19px; font-weight: 700; fill: #ffd84d; }}
      svg.qov .hm {{ font-size: 17px; font-weight: 700; fill: #aeb6c0; }}
      svg.qov .lb {{ font-size: 15px; fill: {GREY}; }}
      svg.qov .box  {{ fill: #161b21; stroke: #2a323c; stroke-width: 1.5; }}
      svg.qov .mod  {{ fill: #161b21; stroke: #ffd84d; stroke-width: 2; }}
      svg.qov .gold {{ fill: #1d1a0e; stroke: #ffd84d; stroke-width: 2.5; }}
      svg.qov .dash {{ fill: none; stroke: #4a5562; stroke-width: 1.5; stroke-dasharray: 6 6; }}
      svg.qov .ln {{ stroke: {GREY}; stroke-width: 2; fill: none; }}
      svg.qov .gl {{ stroke: #ffd84d; stroke-width: 2.5; fill: none; }}
      svg.qov .ov-beam, svg.qov .ov-ring {{ display: none; fill: none; }}
      svg.qov .chip {{ fill: #171d24; stroke: #313b47; stroke-width: 1.2; animation: qov-chip {CYCLE}s ease-out infinite; }}
      svg.qov .chip-more {{ fill: none; stroke-dasharray: 3 3; animation: none; }}
      svg.qov .chip-t {{ font-size: 10px; font-weight: 700; letter-spacing: .03em; fill: #c9d0d8; }}
      svg.qov .ocr {{ fill: #1d1a0e; stroke: #ffd84d; stroke-opacity: .55; stroke-width: 1.2; }}
      svg.qov .ocr-t {{ font-size: 12px; font-weight: 700; fill: #e8ebef; }}
      svg.qov .beam {{ animation: qov-scan .6s ease-in-out infinite alternate; }}
      svg.qov .beam-l {{ stroke: #ffd84d; stroke-width: 1.6; stroke-linecap: round; }}
      svg.qov .glint {{ stroke: #fff; stroke-width: 2.2; stroke-linecap: round; stroke-dasharray: 2 30; stroke-dashoffset: 3.5; animation: qov-glint 1.1s linear infinite; }}
      svg.qov .fl {{ fill: none; stroke-width: 2; stroke-linecap: round; stroke-dasharray: 1 11; animation: qov-flow .9s linear infinite; }}
      svg.qov .fl-ln {{ stroke: #e8ebef; opacity: .55; }} svg.qov .fl-gl {{ stroke: #fff4bf; opacity: .8; }} svg.qov .fl-tl {{ stroke: #c4fff7; opacity: .75; }}
      @keyframes qov-flow {{ to {{ stroke-dashoffset: -12; }} }}
      svg.qov .pk-ln {{ fill: #e8ebef; }} svg.qov .pk-gl {{ fill: #ffd84d; }} svg.qov .pk-tl {{ fill: {TEAL}; }}
      @keyframes qov-chip {{ 0%, 14%, 100% {{ stroke: #313b47; fill: #171d24; }} 5% {{ stroke: #ffd84d; fill: #262110; }} }}
      @keyframes qov-glint {{ 0% {{ stroke-dashoffset: 3.5; opacity: 0; }} 12% {{ opacity: 1; }} 60% {{ opacity: 1; }} 72%, 100% {{ stroke-dashoffset: -11.5; opacity: 0; }} }}
      @keyframes qov-scan {{ from {{ transform: translateY(0); }} to {{ transform: translateY(11px); }} }}
      @media (prefers-reduced-motion: reduce) {{ svg.qov .pk {{ display: none; }} svg.qov .glint {{ display: none; }} svg.qov .chip, svg.qov .beam, svg.qov .fl {{ animation: none; }} }}
    </style>
    <pattern id="qov-grid" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r="1" fill="#2a323c"/></pattern>
    <radialGradient id="qov-fade" cx="50%" cy="45%" r="65%"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <linearGradient id="qov-tail" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b4c7e"/><stop offset="1" stop-color="#2f8a86"/></linearGradient>
    <mask id="qov-vignette"><rect width="{W}" height="{H}" fill="url(#qov-fade)"/></mask>
  </defs>
  <rect width="{W}" height="{H}" fill="#101418"/>
  <rect width="{W}" height="{H}" fill="url(#qov-grid)" mask="url(#qov-vignette)"/>

  <!-- Title -->
  <!-- the qaechi mark for dark backgrounds (docs/assets/brand/qaechi-mark-dark.svg), 56 x 40 -->
  <g transform="translate(40,42) scale(0.15) translate(-84,-86)">
    <rect x="110" y="152" width="140" height="36" rx="18" fill="#4a5562"/>
    <g transform="translate(222 52) scale(0.62)"><path d="M176,182 L52,268 C38,278 48,298 64,290 L192,222 Z" fill="url(#qov-tail)"/></g>
    <rect x="88" y="212" width="324" height="76" rx="14" fill="#ffd84d" transform="rotate(-2 250 250)"/>
    <rect x="110" y="232" width="230" height="36" rx="18" fill="#101418"/>
    <rect x="110" y="312" width="180" height="36" rx="18" fill="#4a5562"/>
    <g transform="translate(222 52) scale(0.62)"><g stroke="#f3f0ea" stroke-width="8" stroke-linecap="round"><path d="M226,232 L222,252"/><path d="M252,230 L250,252"/></g><path d="M262,80 C292,60 332,72 338,102 L378,117 L336,130 C338,192 300,234 236,238 C202,240 172,226 158,204 C148,186 160,166 182,148 C204,128 232,104 248,90 C252,86 256,83 262,80 Z" fill="#f3f0ea"/><path d="M337,138 C336,200 298,236 236,238 C206,238 184,230 170,218 C232,216 300,194 337,138 Z" fill="#101418"/><path d="M200,148 C222,126 252,116 272,122 C262,144 236,160 196,168 C192,160 194,154 200,148 Z" fill="#101418"/><circle cx="314" cy="102" r="7" fill="#101418"/></g>
  </g>
  <text x="108" y="76" style="font-size:32px;font-weight:700">qaechi<tspan style="font-weight:400;fill:#c9d0d8">{t['title_rest']}</tspan><tspan style="fill:#ffd84d">{t['title_hl']}</tspan><tspan style="font-weight:400;fill:#c9d0d8">{t['title_tail']}</tspan></text>

  <!-- qaechi-parser (a module: yellow border) -->
  <g class="ov-n" style="--i:1"><rect class="mod" x="250" y="128" width="380" height="196" rx="16" style="fill:#13171c"/>
  <text x="272" y="160" class="mono" style="font-size:17px;font-weight:700;fill:#ffd84d">qaechi-parser</text></g>

  <!-- flows (under the nodes) -->
  {flow(1, "M218,186 C240,186 246,214 270,214")}
  {flow(1, "M218,286 C240,286 246,254 270,254")}
  {flow(2, "M404,234 L432,234")}
  {flow(3, "M523,270 L523,352")}
  {flow(3, "M612,234 L666,234", gold=True)}
  {flow(5, "M830,206 C850,206 848,180 866,180", gold=True)}
  {flow(5, "M830,262 C850,262 848,280 866,280", gold=True)}
  {flow(7, "M210,472 L236,472")}
  {flow(8, "M396,472 L422,472")}
  {flow(9, "M562,472 L588,472")}
  {flow(10, "M768,472 L794,472")}
  {flow(11, "M954,472 C1000,472 1004,440 1004,316")}
  {flow(11, "M954,490 C1036,490 1068,476 1068,436 L1068,198 C1068,186 1064,180 1056,180")}
  {flow(3, "M646,384 C618,384 604,330 604,274")}
  {flow(9, "M210,543 C224,543 222,552 236,552")}
  {flow(9, "M210,587 C224,587 222,572 236,572")}
  {flow(10, "M396,548 C452,548 494,540 494,508")}
  {flow(10, "M396,576 L512,576")}
  {flow(12, "M876,504 L876,526")}

  <text class="lb ov-n" x="533" y="343" style="--i:4">{t['no']}</text>
  <text class="lb ov-n" x="636" y="222" style="--i:4;fill:#ffd84d">{t['yes']}</text>

  <!-- documents -->
  {node(0, 40, 154, 178, 64, t['structured'], icon="doc")}
  {node(0, 40, 254, 178, 64, t['unstructured'], icon="doc2")}
  <g class="ov-n" style="--i:0">{inputs(t)}</g>

  <!-- inside qaechi-parser -->
  {node(2, 274, 198, 130, 72, t['extract'])}
  {node(3, 436, 198, 176, 72, t['check'], kind="ext", tcls="hy", extra=" gold")}
  <rect class="ov-ring ov-ring-tail" x="436" y="198" width="176" height="72" rx="12" pathLength="1"/>
  <rect class="ov-ring" x="436" y="198" width="176" height="72" rx="12" pathLength="1"/>
  {node(4, 433, 356, 180, 56, t['review'], kind="dash", icon="admin", tcls="hm")}
  {node(3, 646, 356, 212, 56, t['evaluator'], icon="model")}
  <text class="lb ov-n" x="752" y="430" text-anchor="middle" style="--i:3;font-size:13px">{t['evaluator_note']}</text>
  <g class="ov-n" style="--i:3">{mask_pill(t)}</g>

  <!-- example JSON -->
  <g class="ov-n" style="--i:4"><g class="ov-b">
    <rect class="box" x="670" y="168" width="160" height="132" rx="12"/>
    <text class="mono lb" x="812" y="190" text-anchor="end" style="font-size:12px">JSON</text>
    <text class="mono ov-fill" x="688" y="196" style="--i:0;font-size:18px;fill:#c9d0d8">{{</text>
    <rect class="ov-fill" x="702" y="208" width="36" height="9" rx="4.5" fill="#4a5562" style="--i:1"/>
    <rect class="ov-fill" x="744" y="208" width="58" height="9" rx="4.5" fill="#c9d0d8" style="--i:1"/>
    <rect class="ov-fill ov-hl" x="698" y="225" width="114" height="17" rx="4" fill="#ffd84d" style="--i:2"/>
    <rect class="ov-fill" x="702" y="229" width="36" height="9" rx="4.5" fill="#101418" fill-opacity=".55" style="--i:2"/>
    <rect class="ov-fill" x="744" y="229" width="50" height="9" rx="4.5" fill="#101418" fill-opacity=".8" style="--i:2"/>
    <rect class="ov-fill" x="702" y="250" width="36" height="9" rx="4.5" fill="#4a5562" style="--i:3"/>
    <rect class="ov-fill" x="744" y="250" width="22" height="9" rx="4.5" fill="#c9d0d8" style="--i:3"/>
    <text class="mono ov-fill" x="688" y="284" style="--i:3;font-size:18px;fill:#c9d0d8">}}</text>
  </g></g>

  <!-- destinations -->
  {node(6, 870, 148, 180, 64, t['rag'], icon="rag")}
  {node(6, 870, 248, 180, 64, t['db'], icon="db")}

  <!-- how it runs -->
  {node(7, 40, 440, 170, 64, t['apps'], icon="app")}
  {node(8, 240, 440, 156, 64, "parser API", kind="mod")}
  {node(9, 426, 440, 136, 64, "Kafka", icon="kafka")}
  {node(10, 592, 440, 176, 64, "parser workers", kind="mod")}
  {node(11, 798, 440, 156, 64, "qaechi-sink", kind="mod", mono=True)}

  <!-- whole archives -->
  {node(8, 40, 524, 170, 38, t['archive'], icon="doc")}
  {node(8, 40, 568, 170, 38, t['web'], icon="web")}
  {node(9, 240, 530, 156, 64, "qaechi-batch", kind="mod", mono=True)}
  {node(12, 798, 530, 196, 64, t['lake'], icon="lake")}
  {node(11, 516, 552, 260, 48, t['report'], icon="doc")}
  <text class="lb mono ov-n" x="762" y="576" text-anchor="end" dominant-baseline="central" style="--i:11;font-size:12px">JSON<tspan dx="10">CSV</tspan><tspan dx="10">HTML</tspan></text>

  <!-- footer: the other modules -->
  <line x1="40" y1="614" x2="1050" y2="614" stroke="#2a323c"/>
  <g class="ov-n" style="--i:13">
    <rect class="mod" x="40" y="630" width="150" height="30" rx="8" style="stroke-width:1.5"/>
    <text class="mono" x="115" y="645" text-anchor="middle" dominant-baseline="central" style="font-size:13px">qaechi-contracts</text>
    <rect class="mod" x="200" y="630" width="122" height="30" rx="8" style="stroke-width:1.5"/>
    <text class="mono" x="261" y="645" text-anchor="middle" dominant-baseline="central" style="font-size:13px">qaechi-stack</text>
    <rect class="mod" x="332" y="630" width="140" height="30" rx="8" style="stroke-width:1.5"/>
    <text class="mono" x="402" y="645" text-anchor="middle" dominant-baseline="central" style="font-size:13px">qaechi-security</text>
    {EVAL_PILL}
  </g>
  <text x="1050" y="650" class="lb" style="font-size:14px;fill:#ffd84d" text-anchor="end">qaechi.github.io</text>
</svg>
"""


# ---- Stack cards for the home page coverflow ----------------------------------------------
# Five cards per language, docs/assets/concept/qaechi-stack-<key>-<lang>.svg: the overview above
# as each stack runs it. Library to Batch share the overview's layout and grow card by card;
# Enterprise has its own layout in the same frame. What a stack adds is teal; what it keeps from
# the stack before looks as on the overview. Title, background and footer are the overview's, and
# a badge says which stack it is. Enterprise shows features only: the relay's tool and settings,
# the scaling threshold and the runbook count are empty hatched bars (no hidden text in the file).
# The home page block between the overview markers in each index.md is written from CARDS too.

TEAL = "#2fd3c2"
STACK_KEYS = ["library", "lite", "scale", "batch", "enterprise"]
STACK_NAMES = ["Library", "Lite", "Scale", "Batch", "Enterprise"]
DEFAULT_STACK = 1  # Lite: the card shown first, and the picture without JS

CARDS = {
    "en": dict(
        tags=["Python library", "One server", "Large-scale, always on", "Whole archives in bulk",
              "Large-scale, tied to transactions"],
        alts=[
            "qaechi Library: your app imports qaechi-parser as a Python library; every extracted value passes the evidence check, and only verified values reach the RAG index and your DB",
            "qaechi Lite: on one server, the parser API and dashboards are added, and your apps call extraction over the API",
            "qaechi Scale: Kafka, parser workers and qaechi-sink are added for steady high volume, and the sink writes to your DB and the RAG index",
            "qaechi Batch: qaechi-batch feeds a whole document archive, or the web pages it crawls, through Kafka and writes a report per run, and qaechi-sink also writes a Parquet data lake",
            "qaechi Enterprise: a parse request committed with the business transaction reaches Kafka through a CDC relay with nothing lost, and parser workers that scale on Kubernetes use an in-house LLM; settings are not shown",
        ],
        label="qaechi stacks", more="And more components not shown here",
        added="Added in this stack", dashboard="Dashboards",
        tx="Business transaction", tx_data="Business data", tx_req="Parse request", tx_note="One commit, no request lost",
        relay_note="In order, nothing lost", llm="In-house LLM", llm_note="No outside traffic",
        k8s="Kubernetes autoscaling", k8s_note="0 to N with the load, threshold", relay_cfg="Relay settings",
        chips=[("Observability", ["Logs, metrics, traces to your platform"]),
               ("Alerts and incidents", ["Runbooks", "and recovery drills"]),
               ("Air-gapped deploy", ["Image mirrors, signature checks"]),
               ("Managed services", ["Managed Kafka and databases"])],
    ),
    "ko": dict(
        tags=["Python 라이브러리", "서버 1대 운영", "대규모 상시 처리", "문서 아카이브 일괄 처리", "트랜잭션 연계 대규모 처리"],
        alts=[
            "qaechi Library: 업무 앱이 qaechi-parser를 Python 라이브러리로 불러오고, 추출한 모든 값이 근거 검증을 거쳐 검증된 값만 RAG 인덱스와 업무 DB에 적재됩니다",
            "qaechi Lite: 서버 1대에 parser API와 대시보드가 추가되어 업무 앱이 API로 추출을 요청합니다",
            "qaechi Scale: Kafka, parser workers, qaechi-sink가 추가되어 대용량을 상시 처리하고, sink가 업무 DB와 RAG 인덱스에 적재합니다",
            "qaechi Batch: qaechi-batch가 문서 보관소 전체나 크롤링한 웹 페이지를 Kafka로 발행하고 실행마다 리포트를 생성하며, qaechi-sink는 Parquet 데이터 레이크에도 적재합니다",
            "qaechi Enterprise: 업무 트랜잭션과 함께 commit된 파싱 요청이 CDC relay를 거쳐 유실 없이 Kafka로 전달되고, Kubernetes에서 자동 확장되는 parser workers가 사내 LLM을 사용합니다. 세부 설정은 표시하지 않습니다",
        ],
        label="qaechi 스택", more="이 밖에도 더 많은 구성이 포함됩니다",
        added="이 스택에서 추가", dashboard="대시보드",
        tx="업무 트랜잭션", tx_data="업무 데이터", tx_req="파싱 요청", tx_note="한 번에 commit하여 요청 유실 없음",
        relay_note="유실 없이 순서대로 전달", llm="사내 LLM", llm_note="외부 통신 차단",
        k8s="Kubernetes 자동 확장", k8s_note="처리량에 따라 0에서 N까지, 기준값", relay_cfg="relay 설정",
        chips=[("관측성 연동", ["로그, 지표, 트레이스를 사내 플랫폼으로"]),
               ("경보와 장애 대응", ["운영 런북", "종과 복구 검증"]),
               ("폐쇄망 배포", ["이미지 미러와 서명 확인"]),
               ("관리형 서비스 연동", ["관리형 Kafka와 DB"])],
    ),
    "ja": dict(
        tags=["Python ライブラリ", "サーバー 1 台で運用", "大規模な常時処理", "アーカイブの一括処理", "トランザクション連携の大規模処理"],
        alts=[
            "qaechi Library: 業務アプリが qaechi-parser を Python ライブラリとして読み込み、抽出したすべての値が根拠チェックを通り、確認できた値だけが RAG 索引と業務 DB に入ります",
            "qaechi Lite: サーバー 1 台に parser API とダッシュボードが加わり、業務アプリは API で抽出を依頼します",
            "qaechi Scale: Kafka、parser workers、qaechi-sink が加わって大量の処理を常時こなし、sink が業務 DB と RAG 索引に書き込みます",
            "qaechi Batch: qaechi-batch がアーカイブ全体やクロールした Web ページを Kafka に流して実行ごとにレポートを作り、qaechi-sink は Parquet のデータレイクにも書き込みます",
            "qaechi Enterprise: 業務トランザクションと一緒に commit された解析リクエストが CDC relay を通って欠けずに Kafka に届き、Kubernetes で自動スケールする parser workers が社内 LLM を使います。設定の詳細は表示しません",
        ],
        label="qaechi スタック", more="ほかにも多くの構成を含みます",
        added="このスタックで追加", dashboard="ダッシュボード",
        tx="業務トランザクション", tx_data="業務データ", tx_req="解析リクエスト", tx_note="一度に commit し、要求を失わない",
        relay_note="欠けずに順番どおり配送", llm="社内 LLM", llm_note="外部通信を遮断",
        k8s="Kubernetes 自動スケール", k8s_note="処理量に応じて 0 から N まで、しきい値", relay_cfg="relay 設定",
        chips=[("可観測性の連携", ["ログ、指標、トレースを社内基盤へ"]),
               ("アラートと障害対応", ["運用ランブック", "本と復旧検証"]),
               ("閉域網への配備", ["イメージのミラーと署名確認"]),
               ("マネージド連携", ["マネージド Kafka と DB"])],
    ),
    "zh": dict(
        tags=["Python 库", "单台服务器运行", "大规模常态处理", "文档归档批量处理", "与事务联动的大规模处理"],
        alts=[
            "qaechi Library：业务应用把 qaechi-parser 作为 Python 库调用，抽取的每个值都经过依据校验，只有已验证的值进入 RAG 索引和业务数据库",
            "qaechi Lite：在一台服务器上增加 parser API 和仪表盘，业务应用通过 API 请求抽取",
            "qaechi Scale：增加 Kafka、parser workers 和 qaechi-sink，持续处理大量文档，sink 写入业务数据库和 RAG 索引",
            "qaechi Batch：qaechi-batch 把整个文档归档或抓取的网页送入 Kafka 并为每次运行生成报告，qaechi-sink 也写入 Parquet 数据湖",
            "qaechi Enterprise：与业务事务一起提交的解析请求经 CDC relay 无丢失地送达 Kafka，在 Kubernetes 上自动扩缩的 parser workers 使用内部 LLM；不显示具体配置",
        ],
        label="qaechi 技术栈", more="另含更多未列出的组件",
        added="本栈新增", dashboard="仪表盘",
        tx="业务事务", tx_data="业务数据", tx_req="解析请求", tx_note="一次提交，请求不丢失",
        relay_note="按顺序送达，不丢失", llm="内部 LLM", llm_note="阻断外部通信",
        k8s="Kubernetes 自动扩缩", k8s_note="按处理量从 0 到 N，阈值", relay_cfg="relay 配置",
        chips=[("可观测性对接", ["日志、指标、链路追踪接入内部平台"]),
               ("告警与故障处理", ["运维手册", "份及恢复演练"]),
               ("离线网络部署", ["镜像同步与签名校验"]),
               ("托管服务对接", ["托管 Kafka 与数据库"])],
    ),
}

CARD_CSS = f"""
      svg.qov .nw   {{ fill: #0f1c1d; stroke: {TEAL}; stroke-width: 2; }}
      svg.qov .tl   {{ stroke: {TEAL}; stroke-width: 2.5; fill: none; }}
      svg.qov .tdash {{ fill: none; stroke: {TEAL}; stroke-opacity: .6; stroke-width: 1.5; stroke-dasharray: 6 6; }}
      svg.qov .ht   {{ font-size: 17px; font-weight: 700; fill: {TEAL}; }}
      svg.qov .sm   {{ font-size: 12.5px; fill: {GREY}; }}
      svg.qov .rd   {{ fill: url(#qov-hatch); }}
    </style>
    <marker id="qov-at" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{TEAL}"/></marker>
    <pattern id="qov-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#2a323c"/><rect width="3" height="8" fill="#353f4b"/></pattern>
    <g id="qov-lock"><rect x="1" y="8" width="14" height="10" rx="2.5" fill="{TEAL}"/><path d="M4,8 V5.5 A4,4 0 0 1 12,5.5 V8" fill="none" stroke="{TEAL}" stroke-width="2"/><circle cx="8" cy="13" r="1.6" fill="#0f1c1d"/></g>"""


def text_w(s: str, size: float, bold: bool = False) -> float:
    """Rough rendered width in px (placement only: wide CJK, narrow Latin)."""
    em = 0.0
    for ch in s:
        o = ord(ch)
        if o >= 0x1100 and not 0xFF61 <= o <= 0xFFDC:
            em += 1.0
        elif ch == " ":
            em += 0.28
        elif ch in "il.,:;|!'()-":
            em += 0.3
        elif ch.isupper() or ch in "mwMW":
            em += 0.68
        else:
            em += 0.55
    return em * size * (1.06 if bold else 1.0)


def card_node(x, y, w, h, label, kind="ext", icon=None, new=False, tcls="h", mono=False):
    return node(0, x, y, w, h, label, kind=kind, icon=icon, tcls=tcls, mono=mono, extra=" nw" if new else "")


def card_line(d, new=False, gold=False):
    c, m = ("tl", "qov-at") if new else (("gl", "qov-ay") if gold else ("ln", "qov-ah"))
    # the line, a stream of dots moving along it, and now and then a brighter light
    return (f'<path class="{c}" d="{d}" marker-end="url(#{m})"/><path class="fl fl-{c}" d="{d}"/>'
            + particle(d, c))


def bars(x, y, widths, gap=8):
    out, cx = [], x
    for w in widths:
        out.append(f'<rect class="rd" x="{cx:g}" y="{y}" width="{w}" height="11" rx="3"/>')
        cx += w + gap
    return "".join(out)


def badge_top(lang: str, t: dict, c: dict) -> bool:
    """The stack badge sits on the title line when every card's badge fits beside the title."""
    title_end = 108 + text_w("qaechi", 32, True) + text_w(t["title_rest"] + t["title_tail"], 32) + text_w(t["title_hl"], 32, True)
    widest = max(badge_w(n, g) for n, g in zip(STACK_NAMES, c["tags"]))
    return title_end + 28 < 1050 - widest


def badge_w(name: str, tag: str) -> float:
    return round(text_w(tag, 14) + text_w(name, 20, True) + 12 + 44)


def grow(level: int, t: dict, c: dict) -> str:
    """The overview's layout as Library (0), Lite (1), Scale (2) and Batch (3) run it."""
    master = svg("ko", TEXT["ko"])
    json_card = master[master.index("<!-- example JSON -->"):master.index("<!-- destinations -->")]
    json_card = re.sub(r' class="ov-n" style="--i:\d+"', "", json_card)
    parts = [
        '<rect class="mod" x="250" y="128" width="380" height="196" rx="16" style="fill:#13171c"/>',
        '<text x="272" y="160" class="mono" style="font-size:17px;font-weight:700;fill:#ffd84d">qaechi-parser</text>',
        card_line("M218,186 C240,186 246,214 270,214"), card_line("M218,286 C240,286 246,254 270,254"),
        card_line("M404,234 L432,234"), card_line("M523,270 L523,352"), card_line("M612,234 L666,234", gold=True),
        card_line("M830,206 C850,206 848,180 866,180", gold=True), card_line("M830,262 C850,262 848,280 866,280", gold=True),
        card_line("M646,384 C618,384 604,330 604,274"),
        f'<text class="lb" x="533" y="343">{t["no"]}</text><text class="lb" x="636" y="222" style="fill:#ffd84d">{t["yes"]}</text>',
        card_node(40, 154, 178, 64, t["structured"], icon="doc"), card_node(40, 254, 178, 64, t["unstructured"], icon="doc2"),
        inputs(t),
        card_node(274, 198, 130, 72, t["extract"]),
        node(0, 436, 198, 176, 72, t["check"], kind="ext", tcls="hy", extra=" gold"),
        card_node(433, 356, 180, 56, t["review"], kind="dash", icon="admin", tcls="hm"),
        card_node(646, 356, 212, 56, t["evaluator"], icon="model"),
        f'<text class="lb" x="752" y="430" text-anchor="middle" style="font-size:13px">{t["evaluator_note"]}</text>',
        mask_pill(t),
        json_card,
        card_node(870, 148, 180, 64, t["rag"], icon="rag"), card_node(870, 248, 180, 64, t["db"], icon="db"),
        card_node(40, 440, 170, 64, t["apps"], icon="app"),
    ]
    if level == 0:
        parts += [card_line("M210,472 L276,472 C296,472 300,460 300,330"),
                  '<text class="lb mono" x="222" y="462" style="font-size:13px">import</text>']
    if level >= 1:
        n = level == 1
        parts += [card_node(240, 440, 156, 64, "parser API", kind="mod", new=n),
                  card_line("M210,472 L236,472", new=n),
                  card_node(870, 352, 180, 60, c["dashboard"], new=n)]
    if level == 1:
        parts.append(card_line("M318,440 L318,330", new=True))
    if level >= 2:
        n = level == 2
        parts += [card_node(426, 440, 136, 64, "Kafka", icon="kafka", new=n),
                  card_node(592, 440, 176, 64, "parser workers", kind="mod", new=n),
                  card_node(798, 440, 156, 64, "qaechi-sink", kind="mod", mono=True, new=n),
                  card_line("M396,472 L422,472", new=n), card_line("M562,472 L588,472", new=n),
                  card_line("M768,472 L794,472", new=n), card_line("M954,472 C1000,472 1004,440 1004,316", new=n),
                  card_line("M954,490 C1036,490 1068,476 1068,436 L1068,198 C1068,186 1064,180 1056,180", new=n)]
    if level >= 3:
        parts += [card_node(40, 524, 170, 38, t["archive"], icon="doc", new=True),
                  card_node(40, 568, 170, 38, t["web"], icon="web", new=True),
                  card_node(240, 530, 156, 64, "qaechi-batch", kind="mod", mono=True, new=True),
                  card_node(798, 530, 196, 64, t["lake"], icon="lake", new=True),
                  card_node(516, 552, 260, 48, t["report"], icon="doc", new=True),
                  '<text class="lb mono" x="762" y="576" text-anchor="end" dominant-baseline="central" style="font-size:12px">'
                  'JSON<tspan dx="10">CSV</tspan><tspan dx="10">HTML</tspan></text>',
                  card_line("M210,543 C224,543 222,552 236,552", new=True),
                  card_line("M210,587 C224,587 222,572 236,572", new=True), card_line("M396,548 C452,548 494,540 494,508", new=True),
                  card_line("M396,576 L512,576", new=True), card_line("M876,504 L876,526", new=True)]
    return "\n  ".join(parts)


def enterprise(t: dict, c: dict, llm_y: int) -> str:
    k = TEAL
    note_end = 50 + text_w(c["k8s_note"], 12.5) + 10
    k8s_w = round(text_w(c["k8s"], 12.5) + 30)
    p = [
        # your app and the business transaction (new)
        card_node(40, 112, 262, 56, t["apps"], icon="app"),
        card_line("M171,168 L171,196"),
        '<rect class="nw" x="40" y="200" width="262" height="176" rx="14"/>',
        f'<text class="ht" x="58" y="230">{c["tx"]}</text>',
        f'<rect class="box" x="58" y="246" width="226" height="42" rx="10"/><text class="h" x="76" y="267" dominant-baseline="central" style="font-size:16px">{c["tx_data"]}</text>',
        f'<rect class="mod" x="58" y="296" width="226" height="42" rx="10"/><text class="h" x="76" y="317" dominant-baseline="central" style="font-size:16px">{c["tx_req"]}</text>',
        f'<text class="sm" x="171" y="362" text-anchor="middle">{c["tx_note"]}</text>',
        # the relay (new; its tool is not named)
        card_line("M302,298 L352,298", new=True),
        '<rect class="nw" x="356" y="250" width="236" height="96" rx="14"/>',
        '<text class="ht" x="376" y="280">CDC relay</text><use href="#qov-lock" x="556" y="266"/>',
        bars(376, 294, [132, 58]),
        f'<text class="sm" x="376" y="330">{c["relay_note"]}</text>',
        # Kafka (kept from Scale)
        card_line("M592,298 L640,298", new=True),
        card_node(644, 268, 170, 60, "Kafka", icon="kafka"),
        # in-house LLM (new)
        f'<rect class="nw" x="860" y="{llm_y}" width="190" height="64" rx="12"/>',
        f'<g transform="translate(876,{llm_y + 18})">{ICONS["model"].replace(GREY, k)}</g>',
        f'<text class="h" x="914" y="{llm_y + 26}" style="font-size:16px">{c["llm"]}</text>'
        f'<text class="sm" x="914" y="{llm_y + 46}">{c["llm_note"]}</text>',
        f'<path d="M955,{llm_y + 64} L955,394" stroke="{k}" stroke-width="2" stroke-dasharray="4 5" fill="none" marker-end="url(#qov-at)"/>',
        # Kubernetes (new)
        '<rect class="tdash" x="340" y="398" width="710" height="150" rx="16"/>',
        f'<g transform="translate({838 - k8s_w},410)"><rect width="{k8s_w}" height="26" rx="13" fill="#0f1c1d"/>'
        f'<text x="14" y="18" class="sm" style="fill:{k}">{c["k8s"]}</text></g>',
        card_line("M729,328 C729,380 470,372 470,440", new=True),
        '<rect class="box" x="384" y="420" width="206" height="58" rx="12" opacity=".45"/>',
        '<rect class="box" x="372" y="432" width="206" height="58" rx="12" opacity=".7"/>',
        '<rect class="mod" x="360" y="444" width="206" height="58" rx="12"/>',
        '<text class="h" x="380" y="473" dominant-baseline="central">parser workers</text>',
        f'<text x="526" y="473" dominant-baseline="central" style="font-size:19px;font-weight:700;fill:{k}">×N</text>',
        f'<g transform="translate(360,514)"><rect x="0" y="12" width="8" height="6" rx="1.5" fill="{k}" opacity=".5"/>'
        f'<rect x="11" y="8" width="8" height="10" rx="1.5" fill="{k}" opacity=".65"/><rect x="22" y="3" width="8" height="15" rx="1.5" fill="{k}" opacity=".8"/>'
        f'<rect x="33" y="0" width="8" height="18" rx="1.5" fill="{k}"/><text x="50" y="15" class="sm">{c["k8s_note"]}</text>'
        f'{bars(note_end, 5, [70])}</g>',
        card_line("M566,473 L638,473"),
        card_node(642, 444, 160, 58, "qaechi-sink", kind="mod", mono=True),
        card_line("M802,473 L860,473"),
        card_node(864, 444, 170, 58, t["db"], icon="db"),
        # relay settings: bars only
        '<rect x="40" y="392" width="262" height="146" rx="12" fill="#12191c" stroke="#2a323c"/>',
        f'<text class="sm" x="58" y="416">{c["relay_cfg"]}</text><use href="#qov-lock" x="270" y="402"/>',
        bars(58, 430, [64, 120]), bars(58, 450, [88, 70]), bars(58, 470, [52, 140]), bars(58, 490, [96, 48]), bars(58, 510, [70, 104]),
    ]
    for x, w, (title, sub) in zip((40, 310, 550, 790), (262, 232, 232, 260), c["chips"]):
        if len(sub) == 2:  # "before [count] after": the count is a bar
            bx = 18 + text_w(sub[0], 12.5) + 6
            subs = (f'<text class="sm" x="18" y="40">{sub[0]}</text>{bars(bx, 31, [30])}'
                    f'<text class="sm" x="{bx + 36:g}" y="40">{sub[1]}</text>')
        else:
            subs = f'<text class="sm" x="18" y="40">{sub[0]}</text>'
        p.append(f'<g transform="translate({x},552)"><rect class="nw" width="{w}" height="50" rx="12"/>'
                 f'<text x="18" y="22" style="font-size:15px;font-weight:700">{title}</text>{subs}</g>')
    return "\n  ".join(p)


def card(lang: str, i: int) -> str:
    t, c = TEXT[lang], CARDS[lang]
    name, tag = STACK_NAMES[i], c["tags"][i]
    master = svg(lang, t)
    defs = master[master.index("<defs>"):master.index("</defs>")].replace("    </style>", CARD_CSS, 1)
    title = master[master.index("<!-- Title -->"):master.index("<!-- qaechi-parser")]
    top = badge_top(lang, t, c)
    pw = badge_w(name, tag)
    by, bh = (36, 46) if top else (88, 36)
    badge = (f'<g><rect x="{1050 - pw}" y="{by}" width="{pw}" height="{bh}" rx="{bh // 2}" fill="#161b21" stroke="#2a323c"/>'
             f'<text x="1030" y="{by + bh / 2:g}" text-anchor="end" dominant-baseline="central">'
             f'<tspan style="font-size:14px;fill:{GREY}">{tag}</tspan>'
             f'<tspan dx="12" style="font-size:20px;font-weight:700;fill:{TEAL}">{name}</tspan></text></g>')
    body = enterprise(t, c, 112 if top else 140) if i == 4 else grow(i, t, c)
    more = ""
    if i == 4:  # Enterprise: more than the picture shows
        mw = round(text_w(c["more"], 13) + 46)
        more = (f'<g><rect class="tdash" x="482" y="630" width="{mw}" height="30" rx="15"/>'
                f'<text x="500" y="645" dominant-baseline="central" style="font-size:16px;font-weight:700;fill:{TEAL}">+</text>'
                f'<text x="518" y="645" dominant-baseline="central" style="font-size:13px;fill:#c9d0d8">{c["more"]}</text></g>')
    legend = (f'<g><rect x="760" y="636" width="18" height="18" rx="5" class="nw"/>'
              f'<text x="786" y="650" class="lb" style="font-size:13px">{c["added"]}</text></g>') if i else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" class="qov" viewBox="0 0 {W} {H}" width="{W}" height="{H}" lang="{lang}" role="img" aria-labelledby="qov-s-{lang}">
  <title id="qov-s-{lang}">{c["alts"][i]}</title>
  <!-- Generated by tools/make_overview.py (stack cards): edit CARDS there, not this file. -->
  {defs}</defs>
  <rect width="{W}" height="{H}" fill="#101418"/>
  <rect width="{W}" height="{H}" fill="url(#qov-grid)" mask="url(#qov-vignette)"/>
  {title}
  {badge}
  {body}
  <line x1="40" y1="614" x2="1050" y2="614" stroke="#2a323c"/>
  <rect class="mod" x="40" y="630" width="150" height="30" rx="8" style="stroke-width:1.5"/>
  <text class="mono" x="115" y="645" text-anchor="middle" dominant-baseline="central" style="font-size:13px">qaechi-contracts</text>
  <rect class="mod" x="200" y="630" width="122" height="30" rx="8" style="stroke-width:1.5"/>
  <text class="mono" x="261" y="645" text-anchor="middle" dominant-baseline="central" style="font-size:13px">qaechi-stack</text>
  <rect class="mod" x="332" y="630" width="140" height="30" rx="8" style="stroke-width:1.5"/>
  <text class="mono" x="402" y="645" text-anchor="middle" dominant-baseline="central" style="font-size:13px">qaechi-security</text>
  {more or EVAL_PILL}
  {legend}
  <text x="1050" y="650" class="lb" style="font-size:14px;fill:#ffd84d" text-anchor="end">qaechi.github.io</text>
</svg>
"""


PAGES = {"en": "docs/index.md", "ko": "docs/ko/index.md", "ja": "docs/ja/index.md", "zh": "docs/zh/index.md"}
BLOCK = re.compile(r"<!-- overview:start -->.*?<!-- overview:end -->", re.S)


def block(lang: str) -> str:
    """The home page's coverflow markup: one <img> per stack; without JS only the default shows."""
    c = CARDS[lang]
    up = "" if lang == "en" else "../"
    imgs = []
    for i, (key, name) in enumerate(zip(STACK_KEYS, STACK_NAMES)):
        cls = ' class="is-default"' if i == DEFAULT_STACK else ""
        alt = c["alts"][i].replace('"', "&quot;")
        imgs.append(f'<img{cls} src="{up}assets/concept/qaechi-stack-{key}-{lang}.svg" alt="{alt}" '
                    f'width="{W}" height="{H}" loading="lazy" data-name="{name}" data-tag="{c["tags"][i]}">')
    return ("<!-- overview:start -->\n<!-- Written by tools/make_overview.py: edit CARDS there. -->\n"
            f'<div class="qaechi-overview" data-label="{c["label"]}">\n' +"\n".join(imgs) + "\n</div>\n<!-- overview:end -->")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for lang, t in TEXT.items():
        path = OUT / f"qaechi-overview-{lang}.svg"
        path.write_text(svg(lang, t), encoding="utf-8", newline="\n")
        print(path.relative_to(ROOT))
        for i, key in enumerate(STACK_KEYS):
            path = OUT / f"qaechi-stack-{key}-{lang}.svg"
            path.write_text(card(lang, i), encoding="utf-8", newline="\n")
            print(path.relative_to(ROOT))
        page = ROOT / PAGES[lang]
        text = page.read_text(encoding="utf-8")
        if not BLOCK.search(text):
            raise SystemExit(f"{page.relative_to(ROOT)}: no <!-- overview:start --> ... <!-- overview:end --> block")
        page.write_text(BLOCK.sub(lambda _: block(lang), text), encoding="utf-8", newline="\n")
        print(page.relative_to(ROOT))


if __name__ == "__main__":
    main()
