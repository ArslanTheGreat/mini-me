"""Pass 15 round 11: the page ability pill gets a bright stone side tick so the pill reads richer at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round11(unittest.TestCase):
    def test_page_pill_edge(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal pagePillEdge = frame(page, "Page pill edge", UDim2.fromScale(0.076, 0.222), UDim2.fromScale(0.006, 0.066), Color3.fromRGB(186, 176, 158))\n'
            '\tpagePillEdge.BackgroundTransparency = 0.5\n'
            '\tpagePillEdge.ZIndex = 5'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pillText.TextStrokeTransparency = 0.5'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local pageRank = frame(page'))
        self.assertEqual(body.count('"Page pill edge"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
