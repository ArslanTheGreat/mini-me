"""Pass 1 round 10: the NOT MET veil text is centred inside the 84 x 50 art window.

Veil still covers the whole 96 x 140 card at 45% transparency. Tag sits at 6, 48, 84 x 16 and
Where at 6, 64, 84 x 16 - both inside the art window 6..90, 40..90, never on the title bar,
rarity strip or text box.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARDART.read_text(encoding="utf-8")


class CardPass1Round10(unittest.TestCase):
    def test_veil_covers_the_whole_96_x_140_card(self) -> None:
        body = src()
        self.assertIn('local veil = frame(root, "Not met", UDim2.fromOffset(0, 0), UDim2.fromOffset(CardArt.W, CardArt.H), Color3.fromRGB(12, 10, 14))',
                      body)
        self.assertIn("veil.BackgroundTransparency = 0.45", body)
        self.assertIn("veil.ZIndex = 7", body)

    def test_both_veil_lines_sit_centred_inside_the_art_window(self) -> None:
        body = src()
        self.assertIn('local tag = line(veil, "Tag", 6, 48, 84, 16, 12, Enum.Font.BuilderSansBold,', body)
        self.assertIn('local where = line(veil, "Where", 6, 64, 84, 16, 12, Enum.Font.BuilderSans,', body)
        self.assertIn('"NOT MET", true)', body)
        self.assertIn('g.zoneName or "", true)', body)
        self.assertIn("tag.ZIndex = 8", body)
        self.assertIn("where.ZIndex = 8", body)
        for old in ('"Tag", 6, 30, 60', '"Where", 6, 46, 60'):
            self.assertNotIn(old, body, "old left-aligned veil row is gone")
        for y in (48, 64):
            self.assertGreaterEqual(y, 40)
            self.assertLessEqual(y + 16, 90)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
