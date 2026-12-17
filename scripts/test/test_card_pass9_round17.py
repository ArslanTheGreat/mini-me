"""Pass 9 round 17: the tap page stat strip gets a quiet top highlight inside the plate."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass9Round17(unittest.TestCase):
    def test_page_stat_top(self) -> None:
        body = src()
        clean = (
            '\tlocal statTop = frame(statStrip, "Page stat top", UDim2.fromScale(0.04, 0.08), UDim2.fromScale(0.92, 0.1), TITLE_HIGHLIGHT_INK)\n'
            '\tstatTop.BackgroundTransparency = 0.5\n'
            '\tstatTop.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("statEdge.Parent = statStrip"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local facts = text(page, "Facts"'))
        self.assertEqual(body.count('"Page stat top"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
