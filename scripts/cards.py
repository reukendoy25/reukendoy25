#!/usr/bin/env python3
"""Draw the two live cards on the profile: stats and languages.

Standard library only, so the GitHub Action needs no installs.

What it reads (GitHub REST API, with the GITHUB_TOKEN the Action provides):
  GET /users/{user}                          -> public_repos
  GET /users/{user}/repos?type=owner         -> stars (summed over repos that are not forks)
  GET /search/commits?q=author:{user}+...    -> public commits authored in the last 365 days
  GET /repos/{user}/{repo}/languages         -> bytes per language, summed over repos that are not forks
  POST /graphql  user.contributionsCollection -> the contribution calendar (the green squares)

What it writes, into --out (default: assets/):
  stats-light.svg, stats-dark.svg, languages-light.svg, languages-dark.svg,
  contrib-light.svg, contrib-dark.svg (the calendar, drawn as a scan that sweeps across the year)

A card is rewritten only when its numbers change, so the Action does not commit every day for nothing.
If any API call fails, nothing is written and the old cards stay as they were: a card never shows a
number that was not read from the API.

Local test without the network:
  python3 scripts/cards.py --user reukendoy25 --fixture scripts/fixture.json --out /tmp/cards --today 2026-12-17
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.github.com"
HERE = Path(__file__).resolve().parent
FONTS = HERE.parent / "assets" / "fonts"

# The same design tokens as the portfolio site. Neutral greys only, one accent kept for what is live or
# important (the result numbers, the lattice, the moving dot): cobalt #2448ff on light, #8ea0ff on dark,
# the same pair as the portfolio site.
# No cream or paper tones.
THEMES = {
    "dark": {"ground": "#0c0e10", "surface": "#14171a", "rule": "#23272b",
             "ink": "#e8eaec", "muted": "#8b939b", "accent": "#8ea0ff"},
    "light": {"ground": "#ffffff", "surface": "#f4f5f6", "rule": "#dfe2e5",
              "ink": "#0c0e10", "muted": "#5b636b", "accent": "#2448ff"},
}

# Martian Mono for labels, prompts, numbers and the name; Schibsted Grotesk for running sentences.
MONO_STACK = "'Martian', ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
SANS_STACK = "'Schibsted', -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
CHAR_W = 0.7  # Martian Mono advance width, in em
CARD_H = 212  # both live cards, so they sit side by side at one height


# ---------------------------------------------------------------- fonts and frame

def font_face(family: str, file: str, weight: int) -> str:
    """An @font-face rule with the font inlined. GitHub shows SVGs through <img>, which cannot
    fetch fonts, so the font has to travel inside the file. Falls back to the system mono stack
    if the file is missing."""
    path = FONTS / file
    if not path.exists():
        return ""
    data = base64.b64encode(path.read_bytes()).decode()
    return (f"@font-face{{font-family:'{family}';font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2');}}")


def base_css(t: dict, sans: bool = False) -> str:
    """Martian Mono 400 and 600 in every card; Schibsted Grotesk only where a card has a sentence."""
    return (
        font_face("Martian", "martian-mono-400.woff2", 400)
        + font_face("Martian", "martian-mono-600.woff2", 600)
        + (font_face("Schibsted", "schibsted-grotesk-400.woff2", 400) if sans else "")
        + f"text{{font-family:{MONO_STACK};fill:{t['ink']};}}"
        + f".s{{font-family:{SANS_STACK};}}"
        + f".m{{fill:{t['muted']};}} .a{{fill:{t['accent']};}} .b{{font-weight:600;}}"
    )


def frame(w: int, h: int, t: dict, body: str, title: str, css: str = "", data: dict | None = None,
          sans: bool = False) -> str:
    meta = f"<!-- cards-data: {json.dumps(data, sort_keys=True)} -->\n" if data is not None else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{html.escape(title)}">\n{meta}'
        f"<title>{html.escape(title)}</title>\n"
        f"<style>{base_css(t, sans)}{css}</style>\n"
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="8" fill="{t["ground"]}" '
        f'stroke="{t["rule"]}"/>\n{body}\n</svg>\n'
    )


def prompt(x: int, y: int, code: str, size: int = 12) -> str:
    """A static prompt line. The >>> stays muted here: the accent is kept for the live caret."""
    return (f'<text x="{x}" y="{y}" font-size="{size}"><tspan class="m">&gt;&gt;&gt;</tspan> '
            f'{html.escape(code)}</text>')


def esc(s) -> str:
    return html.escape(str(s))


# ---------------------------------------------------------------- the two cards

def stats_svg(theme: str, user: str, data: dict | None) -> str:
    """data is None for the first committed version, before the Action has run."""
    t = THEMES[theme]
    w, h, fs = 420, CARD_H, 12
    cw = fs * CHAR_W
    out = [prompt(24, 40, f'gh.stats("{user}")')]
    keys = ("public_repos", "stars", "commits_past_year")
    if data is None:
        # Before the Action's first run: the same rows, with None where a number will go, so the card
        # keeps its shape and still shows no number that was not read from the API.
        data_rows = [(k, "None") for k in keys]
        foot, title, meta = "# filled in by the Action on its first run", \
            f"GitHub stats for {user}: not measured yet", None
    else:
        data_rows = [(k, data[k]) for k in keys]
        foot = f"# public activity only; updated {data['as_of']}"
        title = (f"GitHub stats for {user}: {data['public_repos']} public repos, {data['stars']} stars, "
                 f"{data['commits_past_year']} public commits in the past year")
        meta = {k: v for k, v in data.items() if k != "as_of"}
    key_w = max(len(k) for k in keys) + 4  # quotes, colon, space
    y = 76
    for i, (k, v) in enumerate(data_rows):
        lead = "{" if i == 0 else " "
        tail = "," if i < len(data_rows) - 1 else "}"
        out.append(
            f'<text x="24" y="{y}" font-size="{fs}">{lead}<tspan x="{24 + cw:.1f}" class="m">\'{esc(k)}\':</tspan>'
            f'<tspan x="{24 + cw * (key_w + 1):.1f}" class="{"m" if meta is None else "b"}">{esc(v)}</tspan>{tail}</text>')
        y += 26
    out.append(f'<line x1="24" x2="{w - 24}" y1="{h - 40}" y2="{h - 40}" stroke="{t["rule"]}"/>')
    out.append(f'<text x="24" y="{h - 18}" font-size="11" class="m">{esc(foot)}</text>')
    return frame(w, h, t, "\n".join(out), title, data=meta)


def languages_svg(theme: str, user: str, langs: dict[str, int], note: str, top: int = 5) -> str:
    t = THEMES[theme]
    w, h, fs = 420, CARD_H, 12
    total = sum(langs.values()) or 1
    ranked = sorted(langs.items(), key=lambda kv: -kv[1])
    shown = ranked[:top]
    rest = sum(v for _, v in ranked[top:])
    if rest:
        shown.append(("other", rest))
    out = [prompt(24, 40, f'gh.languages("{user}")')]
    y = 70
    bar_x, bar_w = 168, 160
    for name, b in shown:
        pct = 100 * b / total
        label = name if len(name) <= 15 else name[:14] + "."
        other = name == "other"
        out.append(f'<text x="24" y="{y}" font-size="{fs}" class="{"m" if other else ""}">{esc(label)}</text>')
        out.append(f'<rect x="{bar_x}" y="{y - 8}" width="{bar_w}" height="5" fill="{t["rule"]}"/>')
        out.append(f'<rect x="{bar_x}" y="{y - 8}" width="{max(1.5, bar_w * pct / 100):.1f}" height="5" '
                   f'fill="{t["muted"] if other else t["ink"]}"/>')
        out.append(f'<text x="{w - 24}" y="{y}" font-size="{fs}" text-anchor="end" class="{"m" if other else ""}">'
                   f'{pct:.1f}%</text>')
        y += 19
    out.append(f'<line x1="24" x2="{w - 24}" y1="{h - 40}" y2="{h - 40}" stroke="{t["rule"]}"/>')
    out.append(f'<text x="24" y="{h - 18}" font-size="11" class="m"># {esc(note)}</text>')
    title = f"Languages in public repos of {user}: " + ", ".join(f"{n} {100 * b / total:.1f}%" for n, b in shown)
    data = {"languages": dict(ranked)}
    return frame(w, h, t, "\n".join(out), title, data=data)


# ---------------------------------------------------------------- contribution scan

LEVELS = ("NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE")


def mix(a: str, b: str, f: float) -> str:
    """Blend colour a into colour b by f (0 = all b, 1 = all a)."""
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * f + y * (1 - f)):02x}" for x, y in zip(pa, pb))


def level_colours(t: dict) -> list[str]:
    return [t["surface"] if t["ground"] == "#ffffff" else mix(t["rule"], t["ground"], 0.7)] + \
        [mix(t["accent"], t["ground"], f) for f in (0.28, 0.5, 0.74, 1.0)]


def contrib_svg(theme: str, user: str, cal: dict | None) -> str:
    """The contribution calendar as a 53 x 7 grid. A thin scan line sweeps left to right and each week
    lights up as it passes, then the grid holds and fades for the next pass. Under
    prefers-reduced-motion the grid is simply drawn, with no scan. cal is None before the Action's
    first run: the grid is then empty and the card says so, so it never shows a number nobody read."""
    t = THEMES[theme]
    w, cell, gap = 880, 11, 3
    step = cell + gap
    gx, gy = 64, 74
    if cal is None:
        weeks = [[{"date": "", "level": "NONE"}] * 7 for _ in range(53)]
        total_txt, foot = "None", "# filled in from GitHub's contribution calendar on the Action's first run"
        title = f"Contribution calendar for {user}: not read yet"
        meta = None
    else:
        weeks = cal["weeks"][-53:]
        total_txt = str(cal["total"])
        foot = f"# GitHub's own contribution calendar, past year; updated {cal['as_of']}"
        title = f"Contribution calendar for {user}: {cal['total']} contributions in the past year"
        meta = {"total": cal["total"], "weeks": [[d["level"][0] for d in wk] for wk in weeks]}
    cols = level_colours(t)
    h = gy + 7 * step + 64
    period, sweep = 9.0, 3.4
    per_col = sweep / 53
    css = (f".cell{{opacity:1}} .scan{{opacity:0}}"
           f"@media (prefers-reduced-motion: no-preference){{"
           f".wk{{animation:pop {period}s linear infinite backwards}}"
           f"@keyframes pop{{0%{{opacity:0}}3%{{opacity:1}}86%{{opacity:1}}92%,100%{{opacity:0}}}}"
           f".scan{{animation:scan {period}s linear infinite}}"
           f"@keyframes scan{{0%{{opacity:1;transform:translateX(0)}}"
           f"{100 * sweep / period:.2f}%{{opacity:1;transform:translateX({53 * step}px)}}"
           f"{100 * sweep / period + 0.5:.2f}%,100%{{opacity:0;transform:translateX({53 * step}px)}}}}}}")
    out = [prompt(24, 40, f'gh.contributions("{user}")'),
           f'<text x="{w - 24}" y="40" font-size="12" text-anchor="end"><tspan class="b">{esc(total_txt)}</tspan>'
           f'<tspan class="m"> in the past year</tspan></text>']
    # month labels where the month changes along the top
    last_m, last_x = None, -99
    for i, wk in enumerate(weeks):
        d = wk[0].get("date", "")
        if not d:
            continue
        m = int(d[5:7])
        x = gx + i * step
        if m != last_m and x - last_x > 30:
            name = ("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec").split()[m - 1]
            out.append(f'<text x="{x}" y="{gy - 8}" font-size="10" class="m">{name}</text>')
            last_x = x
        last_m = m
    for r, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(f'<text x="24" y="{gy + r * step + 9}" font-size="10" class="m">{name}</text>')
    for i, wk in enumerate(weeks):
        cells = []
        for j, d in enumerate(wk):
            lv = LEVELS.index(d["level"]) if d["level"] in LEVELS else 0
            cells.append(f'<rect x="{gx + i * step}" y="{gy + j * step}" width="{cell}" height="{cell}" rx="2" '
                         f'fill="{cols[lv]}"/>')
        out.append(f'<g class="wk" style="animation-delay:{i * per_col:.3f}s">{"".join(cells)}</g>')
    out.append(f'<rect class="scan" x="{gx - 3}" y="{gy - 4}" width="2" height="{7 * step + 4}" fill="{t["accent"]}"/>')
    lx = w - 24 - 5 * step - 70
    out.append(f'<text x="{lx}" y="{h - 42}" font-size="10" class="m">less</text>')
    for k, c in enumerate(cols):
        out.append(f'<rect x="{lx + 32 + k * step}" y="{h - 51}" width="{cell}" height="{cell}" rx="2" fill="{c}"/>')
    out.append(f'<text x="{lx + 36 + 5 * step}" y="{h - 42}" font-size="10" class="m">more</text>')
    out.append(f'<text x="24" y="{h - 18}" font-size="11" class="m">{esc(foot)}</text>')
    return frame(w, h, t, "\n".join(out), title, css, data=meta)


# ---------------------------------------------------------------- reading the API

class Api:
    def __init__(self, token: str | None, fixture: dict | None = None):
        self.token, self.fixture = token, fixture

    def get(self, path: str):
        if self.fixture is not None:
            if path not in self.fixture:
                raise KeyError(f"fixture has no entry for {path}")
            return self.fixture[path]
        req = urllib.request.Request(API + path, headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "profile-cards",
            **({"Authorization": f"Bearer {self.token}"} if self.token else {}),
        })
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)

    def graphql(self, key: str, query: str, variables: dict):
        if self.fixture is not None:
            if f"graphql:{key}" not in self.fixture:
                raise KeyError(f"fixture has no entry for graphql:{key}")
            return self.fixture[f"graphql:{key}"]
        if not self.token:
            raise ValueError("the GraphQL API needs a token; the Action passes GITHUB_TOKEN")
        body = json.dumps({"query": query, "variables": variables}).encode()
        req = urllib.request.Request(API + "/graphql", data=body, method="POST", headers={
            "Content-Type": "application/json", "User-Agent": "profile-cards",
            "Authorization": f"Bearer {self.token}"})
        with urllib.request.urlopen(req, timeout=30) as r:
            ans = json.load(r)
        if ans.get("errors"):
            raise ValueError(f"GraphQL errors: {ans['errors']}")
        return ans["data"]


CAL_QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { totalContributions weeks { contributionDays { date contributionLevel } } } } } }"""


def calendar(api: Api, user: str, today: dt.date) -> dict:
    c = api.graphql("calendar", CAL_QUERY, {"login": user})["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = []
    for wk in c["weeks"]:
        days = [{"date": d["date"], "level": d["contributionLevel"]} for d in wk["contributionDays"]]
        # the first and last weeks can be short; pad them so every column has seven cells
        if len(days) < 7 and weeks:
            days += [{"date": "", "level": "NONE"}] * (7 - len(days))
        elif len(days) < 7:
            days = [{"date": "", "level": "NONE"}] * (7 - len(days)) + days
        weeks.append(days)
    return {"total": c["totalContributions"], "weeks": weeks, "as_of": today.isoformat()}


def collect(api: Api, user: str, today: dt.date) -> tuple[dict, dict[str, int], int]:
    u = api.get(f"/users/{user}")
    repos, page = [], 1
    while True:
        batch = api.get(f"/users/{user}/repos?type=owner&per_page=100&page={page}")
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    own = [r for r in repos if not r.get("fork") and r["name"].lower() != user.lower()]
    stars = sum(r.get("stargazers_count", 0) for r in own)

    since = (today - dt.timedelta(days=365)).isoformat()
    q = urllib.parse.quote(f"author:{user} committer-date:>={since}", safe=":>=")
    commits = api.get(f"/search/commits?q={q}&per_page=1")["total_count"]

    langs: dict[str, int] = {}
    for r in own:
        for name, b in api.get(f"/repos/{user}/{r['name']}/languages").items():
            langs[name] = langs.get(name, 0) + b

    stats = {"public_repos": u["public_repos"], "stars": stars, "commits_past_year": commits,
             "as_of": today.isoformat()}
    return stats, langs, len(own)


# ---------------------------------------------------------------- writing only on change

DATA_RE = re.compile(r"<!-- cards-data: (.*?) -->")


def same_data(path: Path, svg: str) -> bool:
    if not path.exists():
        return False
    old = DATA_RE.search(path.read_text(encoding="utf-8"))
    new = DATA_RE.search(svg)
    return bool(old and new and old.group(1) == new.group(1))


def write(out: Path, name: str, svg: str) -> bool:
    path = out / name
    if same_data(path, svg):
        print(f"unchanged  {name}")
        return False
    path.write_text(svg, encoding="utf-8")
    print(f"wrote      {name}")
    return True


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--user", default=os.environ.get("GITHUB_REPOSITORY_OWNER", "reukendoy25"))
    ap.add_argument("--out", default=str(HERE.parent / "assets"))
    ap.add_argument("--fixture", help="read API answers from this JSON file instead of the network")
    ap.add_argument("--today", help="YYYY-MM-DD, for tests")
    a = ap.parse_args(argv)

    today = dt.date.fromisoformat(a.today) if a.today else dt.datetime.now(dt.timezone.utc).date()
    fixture = json.loads(Path(a.fixture).read_text()) if a.fixture else None
    api = Api(os.environ.get("GITHUB_TOKEN"), fixture)
    try:
        stats, langs, n = collect(api, a.user, today)
        cal = calendar(api, a.user, today)
    except (urllib.error.URLError, KeyError, ValueError, TimeoutError) as e:
        print(f"API read failed, cards left as they were: {e}", file=sys.stderr)
        return 1

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    note = f"bytes, {n} public repos, updated {today.isoformat()}"
    for theme in THEMES:
        write(out, f"stats-{theme}.svg", stats_svg(theme, a.user, stats))
        write(out, f"languages-{theme}.svg", languages_svg(theme, a.user, langs, note))
        write(out, f"contrib-{theme}.svg", contrib_svg(theme, a.user, cal))
    return 0


if __name__ == "__main__":
    sys.exit(main())
