#!/usr/bin/env python3
"""Draw the cards that do not change by themselves: hero, journey and results.

Run it again only when a fact changes; edit the text in this file and rerun:
  python3 scripts/static_cards.py            (add --first to also reset the three live cards)
It writes hero-*.svg, journey-*.svg and results-*.svg into assets/, each in a light and a dark
version. Standard library only.

How the motion works. GitHub shows a README's SVGs through <img>, which runs no scripts, so every
animation here is CSS @keyframes inside the SVG. Each card is drawn in its finished state first;
the keyframes live inside @media (prefers-reduced-motion: no-preference), so a reader who asked for
less motion, or a viewer that ignores CSS animation, sees the finished card standing still.

Every number comes from the merged CV facts. None is computed or rounded here.
"""
from __future__ import annotations

import html
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cards  # noqa: E402  (shared design tokens, fonts and frame)

OUT = Path(__file__).resolve().parent.parent / "assets"
USER = "reukendoy25"
CW = cards.CHAR_W  # Martian Mono advance width, em
RM = "@media (prefers-reduced-motion: no-preference)"


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def pct(t: float, total: float) -> str:
    return f"{100 * max(0.0, min(t, total)) / total:.2f}%"


# ---------------------------------------------------------------- gyroid slices for the hero

def gyroid(x: float, y: float, z: float) -> float:
    return math.sin(x) * math.cos(y) + math.sin(y) * math.cos(z) + math.sin(z) * math.cos(x)


def contour_path(level: float, z: float, box: tuple, n: int, periods: float) -> str:
    """Marching squares on one z-slice of the gyroid, joined into polylines."""
    x0, y0, w, h = box
    s = periods * 2 * math.pi / n
    v = [[gyroid(i * s, j * s, z) - level for j in range(n + 1)] for i in range(n + 1)]
    segs = []
    for i in range(n):
        for j in range(n):
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            vals = [v[a][b] for a, b in c]
            pts = []
            for k in range(4):
                a, b = k, (k + 1) % 4
                if (vals[a] > 0) != (vals[b] > 0):
                    t = vals[a] / (vals[a] - vals[b])
                    pts.append((c[a][0] + (c[b][0] - c[a][0]) * t, c[a][1] + (c[b][1] - c[a][1]) * t))
            if len(pts) == 2:
                segs.append(pts)
            elif len(pts) == 4:
                segs += [pts[:2], pts[2:]]
    sx, sy = w / n, h / n
    segs = [[(x0 + p[0] * sx, y0 + p[1] * sy) for p in sg] for sg in segs]
    key = lambda p: (round(p[0], 1), round(p[1], 1))
    adj = defaultdict(list)
    for k, (a, b) in enumerate(segs):
        adj[key(a)].append(k)
        adj[key(b)].append(k)
    used, lines = [False] * len(segs), []
    for k in range(len(segs)):
        if used[k]:
            continue
        used[k] = True
        line = list(segs[k])
        for tail in (True, False):
            while True:
                p = line[-1] if tail else line[0]
                nxt = [m for m in adj[key(p)] if not used[m]]
                if not nxt:
                    break
                m = nxt[0]
                used[m] = True
                q = segs[m][1] if key(segs[m][0]) == key(p) else segs[m][0]
                line.append(q) if tail else line.insert(0, q)
        lines.append(line)
    return "".join("M" + " ".join(f"{x:.1f} {y:.1f}" for x, y in l) for l in lines)


# ---------------------------------------------------------------- hero

REPL = [
    ("ritwik.building", "'Draxel, a job-search tool for the Indian market'"),
    ("ritwik.mtech", "'a generative model for printable metal lattices'"),
    ("ritwik.open_to", "['ML engineering', 'product']"),
]
SLICES = 8


def hero(theme: str) -> str:
    t = cards.THEMES[theme]
    w, h = 880, 352
    fs, lh = 13, 21
    cw = fs * CW
    x0 = 36
    xin = x0 + 4 * cw
    art = (548, 52, 312, 260)

    # the typing timeline, in seconds, for one 15 s loop
    period, per_char, gap = 15.0, 0.07, 0.9
    hold_end, gone = 13.6, 14.1
    P = lambda s: pct(s, period)
    starts, ends = [], []
    s = 0.7
    for inp, _ in REPL:
        starts.append(s)
        ends.append(s + len(inp) * per_char)
        s = ends[-1] + 0.3 + gap
    last_prompt = ends[-1] + 0.6

    css = [
        ".name{font-size:38px;font-weight:600;letter-spacing:-1.2px;}"
        ".lede{font-size:17px;}"
        ".cov{display:none} .sl{opacity:0} .sl0{opacity:1}",
        RM + "{",
        "  .cov{display:inline}",
        "  .blink{animation:blink 1s steps(1,end) infinite} @keyframes blink{0%{opacity:1}50%{opacity:0}}",
        # lattice: eight slices through one period of the gyroid, cross-fading in turn, so the art
        # reads as a cut moving through the lattice
        f"  .sl{{animation:sl {SLICES}s linear infinite}}"
        "  @keyframes sl{0%,12.5%{opacity:1}20%,93%{opacity:0}100%{opacity:1}}"
        f"  .zl{{animation-name:zl}} @keyframes zl{{0%,12.4%{{opacity:1}}12.5%,100%{{opacity:0}}}}",
    ]
    for k in range(SLICES):
        css.append(f"  .sl{k}{{animation-delay:-{(SLICES - k) % SLICES}s}}")
    body = []
    for i, (inp, out) in enumerate(REPL):
        n = len(inp)
        d = n * cw
        y = 190 + i * 2 * lh + i * 4
        s0, s1 = starts[i], ends[i]
        css.append(
            f"  .l{i}{{animation:l{i} {period}s linear infinite}}"
            f"  @keyframes l{i}{{0%,{P(s0 - 0.01)}{{opacity:0}}{P(s0)},{P(hold_end)}{{opacity:1}}{P(gone)},100%{{opacity:0}}}}"
            f"  .k{i}{{animation:k{i} {period}s linear infinite}}"
            f"  @keyframes k{i}{{0%,{P(s0)}{{transform:translateX(0);animation-timing-function:steps({n},end)}}"
            f"{P(s1)},100%{{transform:translateX({d:.1f}px)}}}}"
            f"  .c{i}{{animation:c{i} {period}s linear infinite}}"
            f"  @keyframes c{i}{{0%,{P(s1 + 0.25)}{{opacity:1}}{P(s1 + 0.3)},100%{{opacity:0}}}}"
            f"  .o{i}{{animation:o{i} {period}s linear infinite}}"
            f"  @keyframes o{i}{{0%,{P(s1 + 0.3)}{{opacity:0}}{P(s1 + 0.35)},{P(hold_end)}{{opacity:1}}{P(gone)},100%{{opacity:0}}}}")
        body.append(f"""<g class="l{i}">
  <text x="{x0}" y="{y}" font-size="{fs}" xml:space="preserve"><tspan class="m">&gt;&gt;&gt; </tspan>{esc(inp)}</text>
  <g clip-path="url(#col)"><g class="cov k{i}">
    <rect x="{xin:.1f}" y="{y - 15}" width="{d + 14:.1f}" height="21" fill="{t['ground']}"/>
    <rect class="c{i}" x="{xin + 1:.1f}" y="{y - 12}" width="{cw - 1:.1f}" height="16" fill="{t['accent']}"/>
  </g></g>
  <text class="o{i}" x="{x0}" y="{y + lh}" font-size="{fs}">{esc(out)}</text>
</g>""")
    yp = 190 + 3 * 2 * lh + 3 * 4
    css.append(
        f"  .lp{{animation:lp {period}s linear infinite}}"
        f"  @keyframes lp{{0%,{P(last_prompt - 0.01)}{{opacity:0}}{P(last_prompt)},{P(hold_end)}{{opacity:1}}"
        f"{P(gone)},100%{{opacity:0}}}}")
    body.append(f"""<g class="lp">
  <text x="{x0}" y="{yp}" font-size="{fs}" class="m">&gt;&gt;&gt;</text>
  <rect class="blink" x="{xin + 1:.1f}" y="{yp - 12}" width="{cw - 1:.1f}" height="16" fill="{t['accent']}"/>
</g>""")
    css.append("}")

    # lattice art: two faint fixed slices for depth, eight moving slices on top
    faint = "".join(
        f'<path d="{contour_path(lv, 0.4, art, 40, 1.6)}" stroke="{t["muted"]}" stroke-opacity="0.22" stroke-width="0.8"/>'
        for lv in (0.9, -0.9))
    moving = "".join(
        f'<path class="sl sl{k}" d="{contour_path(0.0, 2 * math.pi * k / SLICES, art, 40, 1.6)}" '
        f'stroke="{t["ink"]}" stroke-opacity="0.75" stroke-width="1.3"/>'
        for k in range(SLICES))
    zlab = "".join(
        f'<text class="m sl zl sl{k}" x="{w - 24}" y="{h - 18}" font-size="11" text-anchor="end">'
        f'z = {2 * math.pi * k / SLICES:.2f}</text>' for k in range(SLICES))

    body_all = f"""
<defs>
  <linearGradient id="fade" x1="0" x2="1" y1="0" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset="0.3" stop-color="#fff" stop-opacity="1"/>
  </linearGradient>
  <mask id="mk"><rect x="{art[0]}" y="{art[1]}" width="{art[2]}" height="{art[3]}" fill="url(#fade)"/></mask>
  <clipPath id="col"><rect x="0" y="0" width="{art[0] - 8}" height="{h}"/></clipPath>
</defs>
<text x="36" y="32" font-size="11" class="m">reukendoy25 / python 3 / Asia/Kolkata</text>
<text x="{w - 24}" y="32" font-size="11" class="m" text-anchor="end">22.32N 87.31E / IIT Kharagpur</text>
<line x1="24" x2="{w - 24}" y1="46" y2="46" stroke="{t['rule']}"/>
<g mask="url(#mk)" fill="none" stroke-linecap="round" stroke-linejoin="round">{faint}{moving}</g>
<text x="34" y="104" class="name">Ritwik Chaturvedi</text>
<text x="36" y="136" class="s lede">Metallurgy at IIT Kharagpur. I build machine learning</text>
<text x="36" y="158" class="s lede">systems end to end, and the product thinking around them.</text>
{''.join(body)}
<text x="{w - 24 - 9 * 11 * CW:.1f}" y="{h - 18}" font-size="11" class="m" text-anchor="end"># gyroid lattice, cut at</text>
{zlab}
"""
    title = ("Ritwik Chaturvedi. Metallurgy at IIT Kharagpur; builds machine learning systems end to end, and the "
             "product thinking around them. A Python prompt types: " +
             "; ".join(f"{a} is {b}" for a, b in REPL) +
             ". Beside it, slices through a gyroid lattice, the kind of structure his M.Tech model designs.")
    return cards.frame(w, h, t, body_all, title, "\n".join(css), sans=True)


# ---------------------------------------------------------------- journey

# (label on the map, latitude, longitude)
PLACES = {
    "kolkata": ("Kolkata", 22.57, 88.36),
    "delhi": ("Delhi NCR", 28.61, 77.21),
    "gurugram": ("Delhi NCR", 28.46, 77.03),
    "kgp": ("Kharagpur", 22.35, 87.31),
    "mumbai": ("Mumbai", 19.08, 72.88),
    "blr": ("Bengaluru", 12.97, 77.59),
}
# (place, when, city as written in the list, what happened there)
STOPS = [
    ("kolkata", "until 2008", "Kolkata", "born here; moved to Delhi in 2008"),
    ("delhi", "2008-2022", "Delhi", "school; JEE Advanced, 2022"),
    ("kgp", "Nov 2022", "Kharagpur", "IIT Kharagpur: B.Tech + M.Tech"),
    ("mumbai", "May-Jul 2024", "Mumbai", "NCAIR, IIT Bombay: vision on a CPU"),
    ("delhi", "Dec 2024-Jan 2025", "New Delhi", "State Bank of Mauritius: card fraud"),
    ("blr", "May-Jul 2025", "Bengaluru", "Groww: voice agent + product"),
    ("gurugram", "Jun-Sep 2025", "Gurugram", "EY: forecasting + finance strategy"),
    ("blr", "May-Jul 2026", "Bengaluru", "NoBroker: price engine + strategy"),
    ("kgp", "now", "Kharagpur", "M.Tech lattices; building Draxel"),
]


def journey(theme: str) -> str:
    t = cards.THEMES[theme]
    w, h = 880, 414
    # map: an equirectangular grid, 68-92 E by 8-32 N, at 12.5 px per degree
    mx0, my0, k = 42, 62, 12.5
    lon0, lat1 = 68, 32
    X = lambda lon: mx0 + (lon - lon0) * k
    Y = lambda lat: my0 + (lat1 - lat) * k
    pts = [(X(PLACES[p][2]), Y(PLACES[p][1])) for p, *_ in STOPS]

    # timeline for one 17 s loop: travel 1.15 s per leg, wait 0.45 s at each stop
    period, travel, dwell, first = 17.0, 1.15, 0.45, 0.6
    P = lambda s: pct(s, period)
    arrive = [first]
    for _ in STOPS[1:]:
        arrive.append(arrive[-1] + dwell + travel)
    leave = [a + dwell for a in arrive]
    hold_end, gone = period - 0.9, period - 0.4

    out = [cards.prompt(24, 36, "ritwik.journey()"),
           f'<text x="{w - 24}" y="36" font-size="11" class="m" text-anchor="end"># where the work happened</text>']

    # graticule every 4 degrees, labelled on the left and bottom edges
    grid = []
    for lon in range(68, 93, 4):
        grid.append(f'<line x1="{X(lon)}" x2="{X(lon)}" y1="{Y(32)}" y2="{Y(8)}"/>')
        grid.append(f'<text x="{X(lon)}" y="{Y(8) + 16}" font-size="9" class="m" text-anchor="middle">{lon}E</text>')
    for lat in range(8, 33, 4):
        grid.append(f'<line x1="{X(68)}" x2="{X(92)}" y1="{Y(lat)}" y2="{Y(lat)}"/>')
        grid.append(f'<text x="{X(68) - 6}" y="{Y(lat) + 3}" font-size="9" class="m" text-anchor="end">{lat}N</text>')
    out.append(f'<g stroke="{t["rule"]}" stroke-dasharray="1 3">' + "".join(g for g in grid if g.startswith("<line"))
               + "</g>" + "".join(g for g in grid if g.startswith("<text")))
    ytc = Y(23.44)
    out.append(f'<line x1="{X(68)}" x2="{X(92)}" y1="{ytc:.1f}" y2="{ytc:.1f}" stroke="{t["muted"]}" '
               f'stroke-opacity="0.5" stroke-dasharray="6 4"/>')
    out.append(f'<text x="{X(68) + 4}" y="{ytc - 5:.1f}" font-size="9" class="m">tropic of cancer, 23.44N</text>')

    css = [".leg{stroke-dashoffset:0} .row{opacity:1} .now{opacity:0} .now8{opacity:1}",
           f".dot{{transform:translate({pts[-1][0]:.1f}px,{pts[-1][1]:.1f}px)}}",
           RM + "{",
           "  .ping{animation:ping 1.6s ease-out infinite;transform-box:fill-box;transform-origin:center}"
           "  @keyframes ping{0%{transform:scale(1);opacity:.7}100%{transform:scale(3.2);opacity:0}}"]

    # legs: each draws itself while the dot travels it, stays, and all fade together before the loop
    legs = []
    for i in range(1, len(STOPS)):
        (xa, ya), (xb, yb) = pts[i - 1], pts[i]
        s0, s1 = leave[i - 1], arrive[i]
        legs.append(f'<path class="leg g{i}" d="M{xa:.1f} {ya:.1f}L{xb:.1f} {yb:.1f}" pathLength="1" '
                    f'stroke-dasharray="1"/>')
        css.append(f"  .g{i}{{animation:g{i} {period}s linear infinite}}"
                   f"  @keyframes g{i}{{0%,{P(s0)}{{stroke-dashoffset:1;opacity:1}}{P(s1)}{{stroke-dashoffset:0}}"
                   f"{P(hold_end)}{{stroke-dashoffset:0;opacity:1}}{P(gone)},100%{{stroke-dashoffset:0;opacity:0}}}}")
    out.append(f'<g fill="none" stroke="{t["ink"]}" stroke-width="1.4" stroke-linecap="round" stroke-opacity="0.8">'
               + "".join(legs) + "</g>")

    # cities: a ring and a label each, drawn once even when visited twice
    seen = {}
    lab_pos = {"Kolkata": (8, 4, "start"), "Delhi NCR": (8, -6, "start"), "Kharagpur": (2, 18, "start"),
               "Mumbai": (-8, 4, "end"), "Bengaluru": (8, 4, "start")}
    for (p, *_), (x, y) in zip(STOPS, pts):
        name = PLACES[p][0]
        if name in seen:
            continue
        seen[name] = (x, y)
        dx, dy, anchor = lab_pos[name]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{t["ground"]}" stroke="{t["ink"]}" stroke-width="1.2"/>')
        out.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" font-size="10" text-anchor="{anchor}">{name}</text>')

    # the moving dot: steps through every stop, waiting at each
    frames = []
    for i, (x, y) in enumerate(pts):
        a = arrive[i]
        frames.append(f"{P(a)},{P(leave[i])}{{transform:translate({x:.1f}px,{y:.1f}px)}}")
    css.append(f"  .dot{{animation:dot {period}s linear infinite}}"
               f"  @keyframes dot{{0%{{transform:translate({pts[0][0]:.1f}px,{pts[0][1]:.1f}px)}}"
               + "".join(frames) + f"100%{{transform:translate({pts[-1][0]:.1f}px,{pts[-1][1]:.1f}px)}}}}")
    out.append(f'<g class="dot"><circle class="ping" cx="0" cy="0" r="4" fill="none" stroke="{t["accent"]}" stroke-width="1.5"/>'
               f'<circle cx="0" cy="0" r="4.2" fill="{t["accent"]}"/></g>')

    # the list on the right, as stations on one line; each row lights up when the dot arrives
    lx, rx0, ry0, rstep = 446, 470, 80, 33.5
    ys = [ry0 + i * rstep for i in range(len(STOPS))]
    out.append(f'<line x1="{lx}" x2="{lx}" y1="{ys[0] - 4}" y2="{ys[-1] - 4}" stroke="{t["rule"]}" stroke-width="2"/>')
    for i, ((p, when, city, what), y) in enumerate(zip(STOPS, ys)):
        nxt = arrive[i + 1] if i + 1 < len(STOPS) else hold_end
        css.append(f"  .r{i}{{animation:r{i} {period}s linear infinite}}"
                   f"  @keyframes r{i}{{0%,{P(arrive[i] - 0.05)}{{opacity:.32}}{P(arrive[i])},{P(hold_end)}{{opacity:1}}"
                   f"{P(gone)},100%{{opacity:.32}}}}"
                   f"  .now{i}{{animation:n{i} {period}s linear infinite}}"
                   f"  @keyframes n{i}{{0%,{P(arrive[i] - 0.05)}{{opacity:0}}{P(arrive[i])},{P(nxt)}{{opacity:1}}"
                   f"{P(nxt + 0.05)},100%{{opacity:0}}}}")
        out.append(f'<g class="row r{i}">'
                   f'<circle cx="{lx}" cy="{y - 4}" r="4" fill="{t["ground"]}" stroke="{t["ink"]}" stroke-width="1.4"/>'
                   f'<text x="{rx0}" y="{y}" font-size="11" class="m">{esc(when)}</text>'
                   f'<text x="{rx0 + 150}" y="{y}" font-size="12" class="b">{esc(city)}</text>'
                   f'<text x="{rx0 + 150}" y="{y + 14}" font-size="12" class="s m">{esc(what)}</text></g>')
        out.append(f'<circle class="now now{i}" cx="{lx}" cy="{y - 4}" r="4.2" fill="{t["accent"]}"/>')
    css.append("}")
    out.append(f'<line x1="24" x2="{w - 24}" y1="{h - 36}" y2="{h - 36}" stroke="{t["rule"]}"/>')
    out.append(f'<text x="24" y="{h - 14}" font-size="11" class="m"># grid: every 4 degrees of latitude and longitude; '
               f'cities placed to scale, borders left out</text>')
    title = "Journey, as a route on a latitude and longitude grid: " + "; ".join(
        f"{when}, {city}: {what}" for _, when, city, what in STOPS) + "."
    return cards.frame(w, h, t, "\n".join(out), title, "\n".join(css), sans=True)


# ---------------------------------------------------------------- results

# key, shown value, bar: (before, after, full scale) or (None, value, full scale) or None
RESULTS = [
    ("nobroker.listings_priced", "'3.8% -> 79.9%'", (3.8, 79.9, 100)),
    ("nobroker.price_error", "'22.4% -> 19%'", (22.4, 19, 25)),
    ("groww.gpu_memory_gb", "'28 -> 4'", (28, 4, 28)),
    ("groww.routing_latency", "'< 5 ms'", None),
    ("sbm.fraud_roc_auc", "0.97", (None, 0.97, 1)),
    ("ey.ev_demand_mape", "'6.43%'", None),
    ("amex.ranking_map_at_7", "0.5695", None),
    ("amex.strategy_accuracy", "'89.1%'", (None, 89.1, 100)),
]


def results(theme: str) -> str:
    t = cards.THEMES[theme]
    w, fs, lh = 880, 13, 27
    h = 66 + lh * len(RESULTS) + 40
    cw = fs * CW
    kw = max(len(k) for k, *_ in RESULTS) + 3
    period = 9.0
    P = lambda s: pct(s, period)
    css = [RM + "{",
           "  .grow{transform-box:fill-box;transform-origin:0 50%}"]
    body = [cards.prompt(24, 40, "ritwik.results")]
    bx, bw = 520, 330
    y = 74
    for i, (k, v, bar) in enumerate(RESULTS):
        lead = "{" if i == 0 else " "
        tail = "," if i < len(RESULTS) - 1 else "}"
        vx = 24 + cw * (kw + 2)
        body.append(f'<text x="24" y="{y}" font-size="{fs}">{lead}<tspan x="{24 + cw:.1f}" class="m">\'{k}\':</tspan>'
                    f'<tspan x="{vx:.1f}" class="b">{esc(v)}</tspan>{tail}</text>')
        if bar:
            before, after, scale = bar
            s0 = 0.5 + i * 0.18
            s1 = s0 + 1.4
            body.append(f'<rect x="{bx}" y="{y - 9}" width="{bw}" height="5" fill="{t["rule"]}"/>')
            if before is not None:
                # grey mark where it started; the accent bar starts there and moves to the result
                body.append(f'<rect x="{bx}" y="{y - 9}" width="{bw * before / scale:.1f}" height="5" fill="{t["muted"]}"/>')
                start = before / after
            else:
                start = 0.0
            body.append(f'<rect class="grow b{i}" x="{bx}" y="{y - 9}" width="{bw * after / scale:.1f}" height="5" '
                        f'fill="{t["accent"]}"/>')
            if before is not None and after < before:
                # a fall: keep the old length visible as an outline so the drop reads
                body.append(f'<rect x="{bx + 0.5}" y="{y - 8.5}" width="{bw * before / scale - 1:.1f}" height="4" '
                            f'fill="none" stroke="{t["muted"]}" stroke-width="1"/>')
            css.append(f"  .b{i}{{animation:b{i} {period}s cubic-bezier(.2,.7,.2,1) infinite}}"
                       f"  @keyframes b{i}{{0%,{P(s0)}{{transform:scaleX({start:.4f})}}{P(s1)},{P(period - 0.6)}"
                       f"{{transform:scaleX(1)}}100%{{transform:scaleX({start:.4f})}}}}")
        y += lh
    css.append("}")
    body.append(f'<line x1="24" x2="{w - 24}" y1="{h - 40}" y2="{h - 40}" stroke="{t["rule"]}"/>')
    body.append(f'<text x="24" y="{h - 18}" font-size="11" class="m"># bars: grey where it started, '
                f'{"cobalt" if theme == "light" else "amber"} where it ended. Each role is written out above.</text>')
    title = ("Results: NoBroker listings priced 3.8% to 79.9%; NoBroker price error 22.4% to 19%; Groww GPU memory "
             "28 GB to 4 GB; Groww routing under 5 ms; SBM card fraud ROC-AUC 0.97; EY EV demand forecast 6.43% MAPE; "
             "AmEx offer ranking MAP@7 0.5695; AmEx strategy track 89.1% accuracy.")
    return cards.frame(w, h, t, "\n".join(body), title, "\n".join(css))


# ---------------------------------------------------------------- first version of the live cards

# Bytes per language in the six public repos, measured from fresh clones on 16 Dec 2026 by file
# extension (carried over from v2; the Action replaces it with GitHub's own counts on its first run).
FIRST_LANGS = {"Python": 366705, "HTML": 39427, "C++": 25479, "Dockerfile": 2608, "Shell": 858}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in cards.THEMES:
        for name, fn in (("hero", hero), ("journey", journey), ("results", results)):
            (OUT / f"{name}-{theme}.svg").write_text(fn(theme), encoding="utf-8")
        if "--first" in sys.argv or not (OUT / f"stats-{theme}.svg").exists():
            (OUT / f"stats-{theme}.svg").write_text(cards.stats_svg(theme, USER, None), encoding="utf-8")
            (OUT / f"languages-{theme}.svg").write_text(cards.languages_svg(
                theme, USER, FIRST_LANGS, "6 public repos, cloned 16 Dec 2026"), encoding="utf-8")
            (OUT / f"contrib-{theme}.svg").write_text(cards.contrib_svg(theme, USER, None), encoding="utf-8")
    for f in sorted(OUT.glob("*.svg")):
        print(f"{f.stat().st_size / 1024:6.1f} KB  {f.name}")


if __name__ == "__main__":
    main()
