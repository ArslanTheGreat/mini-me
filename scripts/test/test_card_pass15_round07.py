"""Pass 15 round 7: the art window gets bold 2 px corner brackets so the art frame reads clearly at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round07(unittest.TestCase):
    def test_art_brackets(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tfor _, bracket in ipairs({\n'
            '\t\t{ 11, 45, 8, 2 }, { 11, 45, 2, 8 },\n'
            '\t\t{ 77, 45, 8, 2 }, { 85, 45, 2, 8 },\n'
            '\t\t{ 11, 83, 8, 2 }, { 11, 77, 2, 8 },\n'
            '\t\t{ 77, 83, 8, 2 }, { 85, 77, 2, 8 },\n'
            '\t}) do\n'
            '\t\tlocal artBracket = frame(root, "Art bracket", UDim2.fromOffset(bracket[1], bracket[2]),\n'
            '\t\t\tUDim2.fromOffset(bracket[3], bracket[4]), Color3.fromRGB(186, 176, 158))\n'
            '\t\tartBracket.BackgroundTransparency = 0.45\n'
            '\t\tartBracket.ZIndex = 4\n'
            '\tend'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('cornerMark.ZIndex = 4'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2b. the rarity strip'))
        self.assertEqual(body.count('"Art bracket"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
