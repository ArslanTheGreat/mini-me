"""Pass 3 round 13: a thin neutral divider separates the tap page bond line from the heritage line."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass3Round13(unittest.TestCase):
    def test_heritage_divider_rule(self) -> None:
        body = src()
        self.assertIn('local heritageRule = frame(page, "Heritage rule", UDim2.fromScale(0.09, 0.934), UDim2.fromScale(0.82, 0.004), FRAME_RIM)', body)
        self.assertIn("heritageRule.ZIndex = 3", body)
        self.assertIn('if g.heritage and g.heritage ~= "" then', body)
        start = body.index('if g.heritage and g.heritage ~= "" then')
        tail = body[start:]
        self.assertLess(tail.index('local heritageRule = frame(page, "Heritage rule"'), tail.index('local heritageLine = text(page, "Heritage"'))
        self.assertIn('local heritageLine = text(page, "Heritage", { x = 0.09, y = 0.94, w = 0.82, h = 0.05 }', body)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
