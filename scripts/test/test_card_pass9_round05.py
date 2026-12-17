"""Pass 9 round 5: the tap page bond fill gets a quiet top highlight line inside the rounded bar."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round05(unittest.TestCase):
    def test_bond_fill_top(self) -> None:
        body = src()
        clean = (
            '\tbondFill.ClipsDescendants = true\n'
            '\tlocal bondFillTop = frame(bondFill, "Bond fill top", UDim2.fromOffset(0, 0), UDim2.new(1, 0, 0, 1), TITLE_HIGHLIGHT_INK)\n'
            '\tbondFillTop.BackgroundTransparency = 0.55\n'
            '\tbondFillTop.ZIndex = 4'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("bondFillCorner.Parent = bondFill"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local bondLine = text(page, "Bond line"'))
        self.assertEqual(body.count('"Bond fill top"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
