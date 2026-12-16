"""Tests for cards.py against scripts/fixture.json (fake API answers). Run: python3 -m unittest scripts/test_cards.py"""
import io, json, re, shutil, sys, tempfile, unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
import xml.dom.minidom

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cards

FIX = str(Path(__file__).resolve().parent / "fixture.json")


def run(out, *extra):
    with redirect_stdout(io.StringIO()) as buf:
        code = cards.main(["--user", "reukendoy25", "--fixture", FIX, "--out", out, "--today", "2026-12-17", *extra])
    return code, buf.getvalue()


class CardsTest(unittest.TestCase):
    def setUp(self):
        self.out = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.out)

    def text(self, name):
        return (Path(self.out) / name).read_text()

    def test_numbers_come_from_the_api(self):
        code, _ = run(self.out)
        self.assertEqual(code, 0)
        s = self.text("stats-light.svg")
        # public_repos from /users, stars 3+1 (fork and profile repo skipped), commits from search
        for k, v in (("public_repos", 8), ("stars", 4), ("commits_past_year", 42)):
            self.assertRegex(s, rf"'{k}':</tspan><tspan x=\"[\d.]+\" class=\"b\">{v}</tspan>")
        self.assertIn("updated 2026-12-17", s)

    def test_languages_summed_and_ranked(self):
        run(self.out)
        s = self.text("languages-dark.svg")
        data = json.loads(re.search(r"<!-- cards-data: (.*?) -->", s).group(1))["languages"]
        self.assertEqual(data, {"Python": 7000, "Jupyter Notebook": 2000, "C++": 900, "HTML": 300,
                                "CSS": 120, "Dockerfile": 100, "Shell": 50, "Makefile": 30})
        total = sum(data.values())
        self.assertIn(f"{100 * 7000 / total:.1f}%", s)
        self.assertIn(">other<", s)  # 8 languages, top 5 shown, rest folded into other

    def test_contribution_calendar(self):
        run(self.out)
        s = self.text("contrib-light.svg")
        fx = json.loads(Path(FIX).read_text())["graphql:calendar"]["user"]["contributionsCollection"]["contributionCalendar"]
        self.assertIn(f'<tspan class="b">{fx["totalContributions"]}</tspan>', s)
        self.assertEqual(s.count('class="wk"'), 53)
        self.assertEqual(len(re.findall(r'<rect x="\d+" y="\d+" width="11" height="11"', s)), 53 * 7 + 5)
        # the scan only runs when the reader has not asked for reduced motion
        self.assertRegex(s, r"@media \(prefers-reduced-motion: no-preference\)\{\.wk\{animation")

    def test_first_version_shows_no_number(self):
        s = cards.contrib_svg("dark", "reukendoy25", None)
        self.assertIn(">None<", s)
        self.assertNotIn("cards-data", s)

    def test_valid_svg_and_size(self):
        run(self.out)
        for f in Path(self.out).glob("*.svg"):
            xml.dom.minidom.parseString(f.read_bytes())
            self.assertLess(f.stat().st_size, 60_000, f.name)
        self.assertEqual(len(list(Path(self.out).glob("*.svg"))), 6)

    def test_only_design_tokens_and_fonts(self):
        run(self.out)
        allowed = {c.lower() for th in cards.THEMES.values() for c in th.values()} | {"#fff"}
        allowed |= {c for th in cards.THEMES.values() for c in cards.level_colours(th)}
        for f in Path(self.out).glob("*.svg"):
            s = f.read_text()
            self.assertLessEqual({c.lower() for c in re.findall(r"#[0-9a-fA-F]{3,6}\b", s)}, allowed, f.name)
            self.assertIn("font-family:'Martian'", s)
            for banned in ("Newsreader", "Plex", "Georgia", "LeetCode", "leetcode"):
                self.assertNotIn(banned, s, f.name)
            self.assertIsNone(re.search(r"(?<!sans-)serif", s), f.name)

    def test_unchanged_numbers_are_not_rewritten(self):
        run(self.out)
        _, log = run(self.out, "--today", "2026-12-17")
        self.assertEqual(log.count("unchanged"), 6)

    def test_failed_read_writes_nothing(self):
        bad = Path(self.out) / "bad.json"
        fx = json.loads(Path(FIX).read_text())
        del fx["/repos/reukendoy25/beta/languages"]
        bad.write_text(json.dumps(fx))
        cards_dir = Path(self.out) / "cards"
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            code = cards.main(["--user", "reukendoy25", "--fixture", str(bad), "--out", str(cards_dir), "--today", "2026-12-17"])
        self.assertEqual(code, 1)
        self.assertFalse(cards_dir.exists())


if __name__ == "__main__":
    unittest.main()
