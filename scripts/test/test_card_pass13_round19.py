"""Pass 13 round 19: the floating card back inset gets four quiet static corner marks."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


class CardPass13Round19(unittest.TestCase):
    def test_back_corners(self) -> None:
        body = COMP.read_text(encoding="utf-8")
        clean = (
            '\tfor _, bracket in ipairs({\n'
            '\t\t{ 0.06, 0.08, 0.10, 0.012 }, { 0.06, 0.08, 0.012, 0.06 },\n'
            '\t\t{ 0.84, 0.08, 0.10, 0.012 }, { 0.938, 0.08, 0.012, 0.06 },\n'
            '\t\t{ 0.06, 0.90, 0.10, 0.012 }, { 0.06, 0.86, 0.012, 0.06 },\n'
            '\t\t{ 0.84, 0.90, 0.10, 0.012 }, { 0.938, 0.86, 0.012, 0.06 },\n'
            '\t}) do\n'
            '\t\tlocal cornerMark = Instance.new("Frame")\n'
            '\t\tcornerMark.Name = "Back corner"\n'
            '\t\tcornerMark.Position = UDim2.fromScale(bracket[1], bracket[2])\n'
            '\t\tcornerMark.Size = UDim2.fromScale(bracket[3], bracket[4])\n'
            '\t\tcornerMark.BackgroundColor3 = Color3.fromRGB(110, 103, 92)\n'
            '\t\tcornerMark.BackgroundTransparency = 0.7\n'
            '\t\tcornerMark.BorderSizePixel = 0\n'
            '\t\tcornerMark.ZIndex = 0\n'
            '\t\tcornerMark.Parent = backInset\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("backInsetFoot.Parent = backInset"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local holder = Instance.new("Frame")'))
        self.assertEqual(body.count('"Back corner"'), 1)
        self.assertEqual(COMP.read_text(encoding="utf-8"), MAP_COMP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
