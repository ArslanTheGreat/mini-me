"""Pass 15 round 1: the card face frame gets bold 2 px corner brackets so the frame reads at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round01(unittest.TestCase):
    def test_frame_brackets(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tfor _, bracket in ipairs({\n'
            '\t\t{ 3, 3, 12, 2 }, { 3, 3, 2, 12 },\n'
            '\t\t{ 81, 3, 12, 2 }, { 91, 3, 2, 12 },\n'
            '\t\t{ 3, 135, 12, 2 }, { 3, 125, 2, 12 },\n'
            '\t\t{ 81, 135, 12, 2 }, { 91, 125, 2, 12 },\n'
            '\t}) do\n'
            '\t\tlocal frameBracket = frame(root, "Frame bracket", UDim2.fromOffset(bracket[1], bracket[2]),\n'
            '\t\t\tUDim2.fromOffset(bracket[3], bracket[4]), Color3.fromRGB(186, 176, 158))\n'
            '\t\tframeBracket.BackgroundTransparency = 0.45\n'
            '\t\tframeBracket.ZIndex = 2\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('frameCorner.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2d. one static 1 px shine line'))
        self.assertEqual(body.count('"Frame bracket"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
