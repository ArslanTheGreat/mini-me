"""Pass 14 round 1: the card face frame gets four quiet stone corner caps so the bold frame reads at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass14Round01(unittest.TestCase):
    def test_card_frame_corners(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tfor _, cap in ipairs({\n'
            '\t\t{ 3, 3, 4, 1 }, { 3, 3, 1, 4 },\n'
            '\t\t{ 89, 3, 4, 1 }, { 92, 3, 1, 4 },\n'
            '\t\t{ 3, 134, 4, 1 }, { 3, 130, 1, 4 },\n'
            '\t\t{ 89, 134, 4, 1 }, { 92, 130, 1, 4 },\n'
            '\t}) do\n'
            '\t\tlocal frameCorner = frame(root, "Frame corner", UDim2.fromOffset(cap[1], cap[2]),\n'
            '\t\t\tUDim2.fromOffset(cap[3], cap[4]), FRAME_RIM)\n'
            '\t\tframeCorner.BackgroundTransparency = 0.45\n'
            '\t\tframeCorner.ZIndex = 2\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('frameLeft.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2d. one static 1 px shine line'))
        self.assertEqual(body.count('"Frame corner"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
