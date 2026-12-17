"""Pass 9 round 4: the tap page rank badge gets a dark lower line inside the plate."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round04(unittest.TestCase):
    def test_page_rank_foot(self) -> None:
        body = src()
        clean = (
            '\tlocal pageRankFoot = frame(pageRank, "Page rank foot", UDim2.fromScale(0.08, 0.8), UDim2.fromScale(0.84, 0.12), TITLE_BAR_INK)\n'
            '\tpageRankFoot.BackgroundTransparency = 0.55\n'
            '\tpageRankFoot.ZIndex = 6'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("pageRankTop.ZIndex = 6"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local sentenceBox = frame(page, "Description box"'))
        self.assertEqual(body.count('"Page rank foot"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
