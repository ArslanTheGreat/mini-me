"""Pass 8 round 5: the tap page rank badge gets a quiet top highlight line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass8Round05(unittest.TestCase):
    def test_page_rank_top_line(self) -> None:
        body = src()
        clean = (
            '\tlocal pageRankTop = frame(pageRank, "Page rank top", UDim2.fromScale(0.08, 0.08), UDim2.fromScale(0.84, 0.12), TITLE_HIGHLIGHT_INK)\n'
            '\tpageRankTop.BackgroundTransparency = 0.35\n'
            '\tpageRankTop.ZIndex = 6'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("pageRankText.ZIndex = 5"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local sentenceBox = frame(page, "Description box"'))
        self.assertEqual(body.count('"Page rank top"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
