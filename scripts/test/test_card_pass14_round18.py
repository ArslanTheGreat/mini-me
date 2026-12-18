"""Pass 14 round 18: the floating card back drop gets four quiet stone corner marks."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


class CardPass14Round18(unittest.TestCase):
    def test_back_drop_corners(self) -> None:
        body = COMP.read_text(encoding="utf-8")
        clean = (
            '\tfor _, cap in ipairs({\n'
            '\t\t{ 0.06, 0.06, 0.08, 0.018 }, { 0.06, 0.06, 0.012, 0.06 },\n'
            '\t\t{ 0.86, 0.06, 0.08, 0.018 }, { 0.928, 0.06, 0.012, 0.06 },\n'
            '\t\t{ 0.06, 0.922, 0.08, 0.018 }, { 0.06, 0.88, 0.012, 0.06 },\n'
            '\t\t{ 0.86, 0.922, 0.08, 0.018 }, { 0.928, 0.88, 0.012, 0.06 },\n'
            '\t}) do\n'
            '\t\tlocal dropCorner = Instance.new("Frame")\n'
            '\t\tdropCorner.Name = "Back drop corner"\n'
            '\t\tdropCorner.Position = UDim2.fromScale(cap[1], cap[2])\n'
            '\t\tdropCorner.Size = UDim2.fromScale(cap[3], cap[4])\n'
            '\t\tdropCorner.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n'
            '\t\tdropCorner.BackgroundTransparency = 0.75\n'
            '\t\tdropCorner.BorderSizePixel = 0\n'
            '\t\tdropCorner.ZIndex = 0\n'
            '\t\tdropCorner.Parent = backDrop\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('backDropTop.Parent = backDrop'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local back = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back drop corner"'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
