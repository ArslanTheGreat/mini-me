"""Pass 2 round 16: brighter neutral paper and line inks raise text contrast on small screens."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


def color(name: str) -> tuple[int, int, int]:
    m = re.search(r"local %s = Color3\.fromRGB\((\d+), (\d+), (\d+)\)" % name, src())
    if not m:
        raise AssertionError("missing colour " + name)
    return tuple(int(v) for v in m.groups())


def lum(c: tuple[int, int, int]) -> float:
    def f(v: int) -> float:
        v = v / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


class CardPass2Round16(unittest.TestCase):
    def test_contrast_ratios(self) -> None:
        paper = color("PAPER")
        line = color("LINE_INK")
        title = color("TITLE_BAR_INK")
        box = color("TEXT_BOX_INK")
        bar = color("RARITY_BAR_INK")
        self.assertEqual(paper, (252, 248, 238))
        self.assertEqual(line, (224, 217, 206))
        self.assertLessEqual(max(paper) - min(paper), 24)
        self.assertLessEqual(max(line) - min(line), 24)
        self.assertGreaterEqual(ratio(paper, title), 14.0)
        self.assertGreaterEqual(ratio(line, box), 12.5)
        body = src()
        ranks = re.findall(r"^\t\w+ = \{ rank = \"\w+\", colour = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", body, re.M)
        self.assertEqual(len(ranks), 5)
        for r, g, b in ranks:
            self.assertGreaterEqual(ratio((int(r), int(g), int(b)), bar), 6.0)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
