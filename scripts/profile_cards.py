#!/usr/bin/env python3
"""Draw the profile header and the result tiles (v5, 23 Dec 2026).

  python3 scripts/profile_cards.py

Writes into assets/:
  header-{light,dark}.svg          880 x 300, for wide screens
  header-mobile-{light,dark}.svg   390 x 430, picked by <picture> below 600 px
  work/<id>-{light,dark}.svg       320 x 88, one real result per project
  stack/scikitlearn-plate.svg      the unchanged scikit-learn mark on a white plate, for the dark theme
  chips/<name>-{light,dark}.svg    a logo and its name as one picture, for the stack section

Needs fontTools (pip install fonttools) to read advance widths and draw the chip names as outlines.
The woff2 files in assets/fonts are subsets (ASCII plus a few marks such as the minus and the
multiplication sign) of Martian Mono and Schibsted Grotesk, instanced at the weights used.

Nothing types and nothing loops for attention. The only motion is the lattice: eight z-slices
through a gyroid that cross-fade slowly, inside @media (prefers-reduced-motion: no-preference),
so a reader who asked for less motion sees a still drawing.

Every number on a tile is copied from the portfolio's src/data.ts (or, for the C++ results,
re-run from the SDE-Projects repo). None is computed here.
"""
from __future__ import annotations

import html
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cards  # noqa: E402  (design tokens, fonts, frame)
from static_cards import contour_path  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "assets"
RM = "@media (prefers-reduced-motion: no-preference)"
SLICES = 8
LINE = "Ask me for the code or the strategy deck. I make both."


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def lattice(t: dict, box: tuple, n: int = 40, periods: float = 1.6, cls: str = "") -> tuple[str, str]:
    """Faint fixed slices for depth, plus eight slices that cross-fade. Returns (svg, css)."""
    faint = "".join(
        f'<path d="{contour_path(lv, 0.4, box, n, periods)}" stroke="{t["muted"]}" '
        f'stroke-opacity="0.25" stroke-width="0.8"/>' for lv in (0.9, -0.9))
    moving = "".join(
        f'<path class="sl sl{k}" d="{contour_path(0.0, 2 * math.pi * k / SLICES, box, n, periods)}" '
        f'stroke="{t["accent"]}" stroke-width="1.4"/>' for k in range(SLICES))
    css = [".sl{opacity:0} .sl0{opacity:1}", RM + "{",
           f"  .sl{{animation:sl {SLICES * 2}s linear infinite}}",
           "  @keyframes sl{0%,12.5%{opacity:1}20%,93%{opacity:0}100%{opacity:1}}"]
    css += [f"  .sl{k}{{animation-delay:-{((SLICES - k) % SLICES) * 2}s}}" for k in range(SLICES)]
    css.append("}")
    svg = (f'<g fill="none" stroke-linecap="round" stroke-linejoin="round" {cls}>{faint}{moving}</g>')
    return svg, "\n".join(css)


def header(theme: str) -> str:
    t = cards.THEMES[theme]
    w, h = 880, 300
    art = (560, 58, 296, 200)
    lat, lcss = lattice(t, art)
    css = (".name{font-size:46px;font-weight:600;letter-spacing:-2.2px;}"
           ".lede{font-size:20px;} .fact{font-size:12px;}" + lcss)
    body = f"""
<defs>
  <linearGradient id="fade" x1="0" x2="1" y1="0" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset="0.35" stop-color="#fff" stop-opacity="1"/>
  </linearGradient>
  <mask id="mk"><rect x="{art[0]}" y="{art[1]}" width="{art[2]}" height="{art[3]}" fill="url(#fade)"/></mask>
</defs>
<text x="32" y="34" font-size="11" class="m">reukendoy25 / IIT Kharagpur / final year</text>
<text x="{w - 24}" y="34" font-size="11" class="m" text-anchor="end">22.32N 87.31E</text>
<line x1="24" x2="{w - 24}" y1="48" y2="48" stroke="{t['rule']}"/>
<g mask="url(#mk)">{lat}</g>
<text x="30" y="122" class="name">Ritwik Chaturvedi</text>
<rect x="32" y="140" width="40" height="3" fill="{t['accent']}"/>
<text x="32" y="180" class="s lede">{esc(LINE)}</text>
<text x="32" y="226" class="fact">B.Tech + M.Tech, Metallurgical and Materials Engineering</text>
<text x="32" y="248" class="fact m">CGPA 8.31 &#183; ML systems, and the product around them</text>
<text x="{w - 24}" y="{h - 20}" font-size="11" class="m" text-anchor="end"># gyroid lattice, the shape my M.Tech model designs</text>
"""
    title = (f"Ritwik Chaturvedi. {LINE} Final year at IIT Kharagpur, B.Tech + M.Tech in Metallurgical and "
             "Materials Engineering, CGPA 8.31. Beside the name, slices through a gyroid lattice.")
    return cards.frame(w, h, t, body, title, css, sans=True)


def header_mobile(theme: str) -> str:
    t = cards.THEMES[theme]
    w, h = 390, 430
    art = (20, 52, 350, 132)
    lat, lcss = lattice(t, art, n=44, periods=2.0)
    css = (".name{font-size:31px;font-weight:600;letter-spacing:-1.6px;}"
           ".lede{font-size:18px;} .fact{font-size:11px;}" + lcss)
    body = f"""
<text x="20" y="32" font-size="10.5" class="m">reukendoy25 / IIT Kharagpur</text>
<text x="{w - 20}" y="32" font-size="10.5" class="m" text-anchor="end">final year</text>
<line x1="16" x2="{w - 16}" y1="42" y2="42" stroke="{t['rule']}"/>
{lat}
<text x="18" y="236" class="name">Ritwik Chaturvedi</text>
<rect x="20" y="252" width="34" height="3" fill="{t['accent']}"/>
<text x="20" y="290" class="s lede">Ask me for the code or the strategy</text>
<text x="20" y="314" class="s lede">deck. I make both.</text>
<text x="20" y="354" class="fact">B.Tech + M.Tech, Metallurgy</text>
<text x="20" y="374" class="fact m">CGPA 8.31 &#183; ML systems + product</text>
<text x="{w - 20}" y="{h - 18}" font-size="10" class="m" text-anchor="end"># gyroid lattice</text>
"""
    title = (f"Ritwik Chaturvedi. {LINE} Final year at IIT Kharagpur, B.Tech + M.Tech in Metallurgy, "
             "CGPA 8.31. Above the name, slices through a gyroid lattice.")
    return cards.frame(w, h, t, body, title, css, sans=True)


# (id, where and when, the number, what it means). Copied from src/data.ts, except udp and
# scheduler, whose numbers were also re-run from SDE-Projects on 23 Dec 2026.
TILES = [
    ("price", "NoBroker / 2026", "79.9%", "of listings priced, up from 3.8%"),
    ("voice", "Groww / 2025", "\u221286%", "GPU memory, 28 GB to 4 GB"),
    ("ev", "EY / 2025", "6.43%", "mean error on held-out days"),
    ("fraud", "State Bank of Mauritius / 2025", "0.97", "ROC-AUC, 555K card transactions"),
    ("vision", "NCAIR, IIT Bombay / 2024", "~30 fps", "stereo depth on a plain CPU"),
    ("amex", "AmEx Campus Challenge / 2026", "23%", "of 500K accounts misvalued"),
    ("lattice", "M.Tech, IIT Kharagpur / 2026", "2.53\u00d7", "faster sampling than 50-step DDIM"),
    ("nl2sql", "IIT Kharagpur / 2026", "17", "metrics every SQL plan is checked against"),
    ("udp", "C++ / 2025", "30%", "packet loss survived, files byte-exact"),
    ("scheduler", "C++ / 2025", "1.2", "ticks mean response time with MLFQ"),
]


def _advance(font_file: str):
    """Width of a string in em, read from the font's own advance widths."""
    from fontTools.ttLib import TTFont
    f = TTFont(cards.FONTS / font_file)
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return lambda s: sum(hmtx[cmap.get(ord(c), cmap[ord("?")])][0] for c in s) / upm


SANS_EM = _advance("schibsted-grotesk-400.woff2")
MONO_EM = _advance("martian-mono-600.woff2")


def wrap(label: str, px: float, size: float) -> list[str]:
    lines, cur = [], ""
    for word in label.split():
        trial = f"{cur} {word}".strip()
        if cur and SANS_EM(trial) * size > px:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    lines += [cur]
    if len(lines) == 2:  # balance two lines so the second is not a lone word
        words = label.split()
        best = min(range(1, len(words)), key=lambda k: max(SANS_EM(" ".join(words[:k])),
                                                          SANS_EM(" ".join(words[k:]))))
        a, b = " ".join(words[:best]), " ".join(words[best:])
        if max(SANS_EM(a), SANS_EM(b)) * size <= px:
            lines = [a, b]
    return lines


def tile(theme: str, where: str, value: str, label: str) -> str:
    """320 x 88: where and when on top; the number in the accent colour; what it means beside it,
    on one or two lines. 320 px so it fits a phone's README column (about 324 px) unscaled."""
    t = cards.THEMES[theme]
    w, h, vs, ls = 320, 88, 30, 13.5
    vx = 20 + MONO_EM(value) * vs - 1.2 * (len(value) - 1) + 14
    lines = wrap(label, w - 18 - vx, ls)
    if len(lines) > 2:
        raise SystemExit(f"label too long for the tile: {label!r}")
    ys = [66] if len(lines) == 1 else [57, 74]
    lab = "".join(f'<text x="{vx:.1f}" y="{y}" class="s lb">{esc(ln)}</text>' for y, ln in zip(ys, lines))
    css = f".v{{font-size:{vs}px;font-weight:600;letter-spacing:-1.2px;}} .lb{{font-size:{ls}px;}}"
    body = f"""
<text x="20" y="28" font-size="10.5" class="m">{esc(where.upper())}</text>
<text x="18" y="70" class="v a">{esc(value)}</text>
{lab}
"""
    return cards.frame(w, h, t, body, f"{value} {label} ({where})", css, sans=True)


def sklearn_plate() -> str:
    """The scikit-learn mark is drawn with black 'learn' lettering, which vanishes on GitHub's dark
    theme, and the project publishes no light-on-dark version. This puts the unchanged mark on a
    small white plate for the dark theme only."""
    src = (OUT / "stack" / "scikitlearn.svg").read_text()
    vb = src.split('viewBox="', 1)[1].split('"', 1)[0]
    inner = src.split(">", 1)[1].rsplit("</svg>", 1)[0]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 72" width="120" height="72">'
            f'<rect width="120" height="72" rx="10" fill="#ffffff"/>'
            f'<svg x="8" y="6" width="104" height="60" viewBox="{vb}">{inner}</svg></svg>\n')



# ---------------------------------------------------------------- stack chips
# A logo and its name in one picture, so a line never breaks between the two (GitHub strips the
# CSS that would otherwise keep them together). The logo file is embedded byte for byte as a
# data: URI, so the mark is unchanged; the name is drawn as outlines from Schibsted Grotesk, so the
# chip needs no font. Text colour follows GitHub's own body text in each theme.
import base64  # noqa: E402

CHIP_INK = {"light": "#1f2328", "dark": "#f0f6fc"}
# (name shown, light logo file, dark logo file or None for the same file)
STACK = {
    "languages": [("Python", "python.svg", None), ("SQL", None, None), ("C++", "cplusplus.svg", None),
                  ("C", "c.svg", None)],
    "modelling": [("scikit-learn", "scikitlearn.svg", "scikitlearn-plate.svg"), ("XGBoost", None, None),
                  ("LightGBM", "lightgbm.svg", None), ("CatBoost", "catboost.svg", None),
                  ("PyTorch", "pytorch.svg", None), ("TensorFlow", "tensorflow.svg", None),
                  ("Keras", "keras.png", None), ("Hugging Face", "huggingface.png", None),
                  ("pandas", "pandas.svg", "pandas-dark.svg")],
    "llm": [("LangChain", "langchain.svg", None), ("LangGraph", "langgraph.svg", None), ("FAISS", None, None),
            ("ChromaDB", "chromadb.svg", None),
            ("MCP", "modelcontextprotocol.svg", "modelcontextprotocol-dark.svg"), ("RAG", None, None)],
    "shipping": [("FastAPI", "fastapi.svg", None), ("Docker", "docker.svg", "docker-dark.svg"),
                 ("GitHub Actions", "githubactions.svg", None), ("AWS S3 and EC2", None, None),
                 ("Cloudflare", "cloudflare.svg", None), ("MLflow", "mlflow.svg", None),
                 ("DVC", "dvc.svg", None), ("Git", "git.svg", None)],
}


def _text_path(text: str, x: float, baseline: float, size: float) -> tuple[str, float]:
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    f = _text_path.font = getattr(_text_path, "font", None) or TTFont(cards.FONTS / "schibsted-grotesk-400.woff2")
    gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
    k = size / upm
    pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
    cx = x
    for ch in text:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, cx, baseline)))
        cx += gs[g].width * k
    return pen.getCommands(), cx - x


def _logo_size(file: str, h: float) -> tuple[float, float]:
    path = OUT / "stack" / file
    if file.endswith(".png"):
        return h, h
    vb = [float(v) for v in path.read_text().split('viewBox="', 1)[1].split('"', 1)[0].split()]
    return h * vb[2] / vb[3], h


def chip(name: str, logo: str | None, theme: str) -> str:
    H, LH, TS = 24, 18, 15
    x, parts = 1, []
    if logo:
        lw, lh = _logo_size(logo, LH)
        if lw > 34:  # wide marks (scikit-learn, Cloudflare, Docker) are scaled down to fit 34 px
            lw, lh = 34, LH * 34 / lw
        mime = "image/png" if logo.endswith(".png") else "image/svg+xml"
        data = base64.b64encode((OUT / "stack" / logo).read_bytes()).decode()
        parts.append(f'<image x="{x}" y="{(H - lh) / 2:.2f}" width="{lw:.2f}" height="{lh:.2f}" '
                     f'href="data:{mime};base64,{data}"/>')
        x += lw + 6
    d, tw = _text_path(name, x, 17, TS)
    parts.append(f'<path d="{d}" fill="{CHIP_INK[theme]}"/>')
    w = x + tw + 1
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{H}" viewBox="0 0 {w:.0f} {H}" '
            f'role="img" aria-label="{html.escape(name)}"><title>{html.escape(name)}</title>{"".join(parts)}</svg>\n')


def chip_slug(name: str) -> str:
    name = name.lower().replace("+", "p")
    return "-".join("".join(c if c.isalnum() else " " for c in name).split())


def stack_markdown() -> str:
    """The README lines for the stack section, printed so they can be pasted in."""
    titles = {"languages": "Languages", "modelling": "Modelling", "llm": "LLM systems", "shipping": "Shipping"}
    out = []
    for group, items in STACK.items():
        cells = []
        for name, _, _ in items:
            s = chip_slug(name)
            cells.append(f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/chips/{s}-dark.svg">'
                         f'<img src="assets/chips/{s}-light.svg" height="24" alt="{name}"></picture>')
        out.append(f"**{titles[group]}**<br>\n" + " &nbsp;\n".join(cells))
    return "\n\n".join(out)


def main() -> None:
    (OUT / "work").mkdir(parents=True, exist_ok=True)
    for theme in cards.THEMES:
        (OUT / f"header-{theme}.svg").write_text(header(theme), encoding="utf-8")
        (OUT / f"header-mobile-{theme}.svg").write_text(header_mobile(theme), encoding="utf-8")
        for tid, where, value, label in TILES:
            (OUT / "work" / f"{tid}-{theme}.svg").write_text(tile(theme, where, value, label), encoding="utf-8")
    (OUT / "stack" / "scikitlearn-plate.svg").write_text(sklearn_plate(), encoding="utf-8")
    (OUT / "chips").mkdir(exist_ok=True)
    for items in STACK.values():
        for name, light, dark in items:
            for theme in cards.THEMES:
                logo = (dark or light) if theme == "dark" else light
                (OUT / "chips" / f"{chip_slug(name)}-{theme}.svg").write_text(chip(name, logo, theme), encoding="utf-8")
    if "--stack-md" in sys.argv:
        print(stack_markdown())
        return
    for f in sorted(list(OUT.glob("header*.svg")) + list((OUT / "work").glob("*.svg"))):
        print(f"{f.stat().st_size / 1024:6.1f} KB  {f.relative_to(OUT)}")


if __name__ == "__main__":
    main()
