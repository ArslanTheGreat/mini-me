"""Pass 14 round 19: the floating card back outer frame gets four quiet stone corner marks."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


class CardPass14Round19(unittest.TestCase):
    def test_back_frame_corners(self) -> None:
        body = COMP.read_text(encoding="utf-8")
        clean = (
            '\tfor _, cap in ipairs({\n'
            '\t\t{ 0.03, 0.04, 0.08, 0.015 }, { 0.03, 0.04, 0.015, 0.06 },\n'
            '\t\t{ 0.89, 0.04, 0.08, 0.015 }, { 0.955, 0.04, 0.015, 0.06 },\n'
            '\t\t{ 0.03, 0.945, 0.08, 0.015 }, { 0.03, 0.90, 0.015, 0.06 },\n'
            '\t\t{ 0.89, 0.945, 0.08, 0.015 }, { 0.955, 0.90, 0.015, 0.06 },\n'
            '\t}) do\n'
            '\t\tlocal frameCorner = Instance.new("Frame")\n'
            '\t\tframeCorner.Name = "Back frame corner"\n'
            '\t\tframeCorner.Position = UDim2.fromScale(cap[1], cap[2])\n'
            '\t\tframeCorner.Size = UDim2.fromScale(cap[3], cap[4])\n'
            '\t\tframeCorner.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n'
            '\t\tframeCorner.BackgroundTransparency = 0.6\n'
            '\t\tframeCorner.BorderSizePixel = 0\n'
            '\t\tframeCorner.ZIndex = 0\n'
            '\t\tframeCorner.Parent = back\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('backInsetFoot.Parent = backInset'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local holder = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back frame corner"'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
