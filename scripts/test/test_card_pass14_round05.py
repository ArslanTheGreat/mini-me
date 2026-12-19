"""Pass 14 round 5: the description page frame gets four quiet stone corner caps."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass14Round05(unittest.TestCase):
    def test_page_frame_corners(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tfor _, cap in ipairs({\n'
            '\t\t{ 0.02, 0.022, 0.018, 0.005 }, { 0.02, 0.022, 0.005, 0.012 },\n'
            '\t\t{ 0.962, 0.022, 0.018, 0.005 }, { 0.975, 0.022, 0.005, 0.012 },\n'
            '\t\t{ 0.02, 0.973, 0.018, 0.005 }, { 0.02, 0.966, 0.005, 0.012 },\n'
            '\t\t{ 0.962, 0.973, 0.018, 0.005 }, { 0.975, 0.966, 0.005, 0.012 },\n'
            '\t}) do\n'
            '\t\tlocal pageCorner = frame(page, "Page corner", UDim2.fromScale(cap[1], cap[2]),\n'
            '\t\t\tUDim2.fromScale(cap[3], cap[4]), FRAME_RIM)\n'
            '\t\tpageCorner.BackgroundTransparency = 0.5\n'
            '\t\tpageCorner.ZIndex = 2\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pageTop.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local band = frame(page, "Page band"'))
        self.assertEqual(body.count('"Page corner"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
