"""Pass 1 round 3: the card gets a Yu-Gi-Oh!-style title bar across the top.

Name moves out of the old footer to the top bar, keeps 16 / 14 / 13 px measured sizes, two-line
wrap, no truncation, and is vertically centred in the bar. The bar is built before the art.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARDART.read_text(encoding="utf-8")


def rect(name: str) -> dict[str, float]:
    found = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, src(), re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", found.group(1))}


class CardPass1Round03(unittest.TestCase):
    def test_title_bar_and_name_row_geometry(self) -> None:
        bar = rect("TITLE_BAR")
        name = rect("NAME")
        rule = rect("TITLE_RULE")
        self.assertEqual(bar, {"x": 6, "y": 6, "w": 84, "h": 32})
        self.assertEqual(name, {"x": 10, "y": 6, "w": 76, "h": 32})
        self.assertGreaterEqual(name["x"], bar["x"])
        self.assertLessEqual(name["x"] + name["w"], bar["x"] + bar["w"])
        self.assertGreaterEqual(name["y"], bar["y"])
        self.assertLessEqual(name["y"] + name["h"], bar["y"] + bar["h"])
        self.assertEqual(rule, {"x": 6, "y": 37, "w": 84, "h": 1}, "rule sits on the bar bottom")
        self.assertEqual(bar["y"] + bar["h"] - rule["y"], 1)

    def test_name_is_drawn_in_the_title_bar_never_cut(self) -> None:
        body = src()
        self.assertIn('local titleBar = frame(root, "Title bar"', body)
        self.assertIn('local titleRule = frame(root, "Title rule"', body)
        self.assertIn('local nameLabel = line(root, "Name", CardArt.NAME.x, CardArt.NAME.y, CardArt.NAME.w, CardArt.NAME.h,',
                      body)
        self.assertIn("Enum.Font.BuilderSansBold", body[body.index('local nameLabel = line(root, "Name"'):])
        self.assertIn("TextService:GetTextSize(safe, candidate, Enum.Font.BuilderSansBold", body)
        self.assertIn("Vector2.new(CardArt.NAME.w, 1000)", body)
        self.assertIn("bounds.Y <= CardArt.NAME.h + 0.5", body)
        self.assertIn("nameLabel.TextWrapped = true", body)
        self.assertIn("nameLabel.TextTruncate = Enum.TextTruncate.None", body)
        self.assertIn("nameLabel.TextYAlignment = Enum.TextYAlignment.Center", body)
        sizes = re.search(r"CardArt\.NAME_SIZES = \{ ([0-9, ]+) \}", body)
        self.assertEqual(tuple(int(v) for v in sizes.group(1).split(",")), (16, 14, 13))

    def test_title_bar_is_built_before_the_art_window(self) -> None:
        body = src()
        self.assertLess(body.index('local titleBar = frame(root, "Title bar"'),
                        body.index('local art = frame(root, "Art"'))
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
