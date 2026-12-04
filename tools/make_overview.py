"""Build the one-page qaechi overview diagram for every site language.

Writes docs/assets/concept/qaechi-overview-<lang>.svg. Same layout for every language; only
the strings in TEXT differ. Keep it a flow: short labels, no sub-lines, and do not name how
extraction works inside (no route names): it is "extract", then "evidence check".
The evaluator model (LangChain) is outside qaechi and grades the evidence; qaechi-sink writes to
your DB and, with pgvector, to the RAG index (evidence vectors); qaechi-batch feeds
whole archives into the same Kafka topic and writes a report per run. qaechi modules have a
brand-yellow border; everything else (documents, apps, Kafka, RAG, databases) is grey with a
common symbol.

The file is a still picture on its own. On the home page, javascripts/qaechi-overview.js
inlines it and stylesheets/extra.css animates it through these hooks, so keep them:
  .ov-n  a node, --i = its step in the flow (reveal order); its inner .ov-b takes hover
  .ov-f  a flow line (pathLength 1, drawn in at step --i); .ov-beam (+ .ov-beam-tail) a light
         running along it now and then
  .ov-ring  a light running around the evidence check's border
  .ov-fill  parts of the JSON card that fill in one by one (--i); .ov-hl the highlighted row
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
        rag="RAG index", db="Your DB", evaluator="Evaluator model", archive="Archive", lake="Data lake", report="Report",
    ),
    "ko": dict(
        title_rest=" — ", title_hl="근거 검증형", title_tail=" 문서 추출 엔진",
        structured="정형 문서", unstructured="비정형 문서", apps="업무 앱",
        extract="추출", check="근거 검증", yes="예", no="아니오", review="관리자 검토",
        rag="RAG 인덱스", db="업무 DB", evaluator="평가 모델", archive="문서 보관소", lake="데이터 레이크", report="리포트",
    ),
    "ja": dict(
        title_rest=" — ", title_hl="根拠検証型", title_tail="ドキュメント抽出エンジン",
        structured="定型文書", unstructured="非定型文書", apps="業務アプリ",
        extract="抽出", check="根拠チェック", yes="はい", no="いいえ", review="管理者確認",
        rag="RAG 索引", db="業務 DB", evaluator="評価モデル", archive="アーカイブ", lake="データレイク", report="レポート",
    ),
    "zh": dict(
        title_rest=" — ", title_hl="依据校验型", title_tail="文档抽取引擎",
        structured="结构化文档", unstructured="非结构化文档", apps="业务应用",
        extract="抽取", check="依据校验", yes="是", no="否", review="管理员复核",
        rag="RAG 索引", db="业务数据库", evaluator="评估模型", archive="文档归档", lake="数据湖", report="报告",
    ),
}

W, H = 1090, 680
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
  {flow(9, "M210,562 L236,562")}
  {flow(10, "M396,548 C452,548 494,540 494,508")}
  {flow(10, "M396,576 L512,576")}
  {flow(12, "M876,504 L876,526")}

  <text class="lb ov-n" x="533" y="343" style="--i:4">{t['no']}</text>
  <text class="lb ov-n" x="636" y="222" style="--i:4;fill:#ffd84d">{t['yes']}</text>

  <!-- documents -->
  {node(0, 40, 154, 178, 64, t['structured'], icon="doc")}
  {node(0, 40, 254, 178, 64, t['unstructured'], icon="doc2")}

  <!-- inside qaechi-parser -->
  {node(2, 274, 198, 130, 72, t['extract'])}
  {node(3, 436, 198, 176, 72, t['check'], kind="ext", tcls="hy", extra=" gold")}
  <rect class="ov-ring ov-ring-tail" x="436" y="198" width="176" height="72" rx="12" pathLength="1"/>
  <rect class="ov-ring" x="436" y="198" width="176" height="72" rx="12" pathLength="1"/>
  {node(4, 433, 356, 180, 56, t['review'], kind="dash", icon="admin", tcls="hm")}
  {node(3, 646, 356, 212, 56, t['evaluator'], icon="model")}
  <text class="lb mono ov-n" x="752" y="430" text-anchor="middle" style="--i:3;font-size:13px">LangChain</text>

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
  {node(8, 40, 530, 170, 64, t['archive'], icon="doc")}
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
  </g>
  <text x="1050" y="650" class="lb" style="font-size:14px;fill:#ffd84d" text-anchor="end">qaechi.github.io</text>
</svg>
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for lang, t in TEXT.items():
        path = OUT / f"qaechi-overview-{lang}.svg"
        path.write_text(svg(lang, t), encoding="utf-8", newline="\n")
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
