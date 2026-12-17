"""Pass 2 round 2: 1 px top highlight on the title bar gives it a calm bevel."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


def rect(name: str) -> dict[str, float]:
    m = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, src(), re.M)
    if not m:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", m.group(1))}


class CardPass2Round02(unittest.TestCase):
    def test_title_highlight_geometry_and_colour(self) -> None:
        hl = rect("TITLE_HIGHLIGHT")
        bar = rect("TITLE_BAR")
        self.assertEqual(hl, {"x": 6, "y": 6, "w": 84, "h": 1})
        self.assertEqual(hl["x"], bar["x"])
        self.assertEqual(hl["y"], bar["y"])
        self.assertEqual(hl["w"], bar["w"])
        body = src()
        m = re.search(r"local TITLE_HIGHLIGHT_INK = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", body)
        self.assertIsNotNone(m)
        r, g, b = (int(v) for v in m.groups())
        self.assertLessEqual(max(r, g, b) - min(r, g, b), 24, "highlight stays neutral stone")
        self.assertIn('local titleTop = frame(root, "Title highlight", UDim2.fromOffset(CardArt.TITLE_HIGHLIGHT.x, CardArt.TITLE_HIGHLIGHT.y),',
                      body)
        self.assertIn("UDim2.fromOffset(CardArt.TITLE_HIGHLIGHT.w, CardArt.TITLE_HIGHLIGHT.h), TITLE_HIGHLIGHT_INK)", body)
        self.assertIn("titleTop.ZIndex = 2", body)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
