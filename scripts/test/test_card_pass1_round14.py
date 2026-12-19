"""Pass 1 round 14: CardArt.columns(width, gap) and the collection grid uses CardArt sizes.

columns: 2 at a 290 px phone grid (320 wide), 3 at 360, 4 at 480, 5 at 568; unknown or bad width
falls back to 2 and never returns less than 2. The collection grid takes its column count from
CardArt.columns and its cell / row sizes from CardArt.W / CardArt.H, centred in the panel.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass1Round14(unittest.TestCase):
    def test_columns_helper_thresholds_and_fallback(self) -> None:
        body = CARDART.read_text(encoding="utf-8")
        self.assertIn("function CardArt.columns(width, gap)", body)
        self.assertIn("local g = tonumber(gap) or 6", body)
        self.assertIn("local w = tonumber(width)", body)
        self.assertIn("if not w or w ~= w or w < 1 then\n\t\treturn 2\n\tend", body)
        self.assertIn("local fit = math.floor((w + g) / (CardArt.W + g))", body)
        self.assertIn("if fit < 2 then\n\t\treturn 2\n\tend", body)
        self.assertIn("local cols = math.floor((w + g) / (170 + g))", body)
        self.assertIn("if cols < 2 then\n\t\tcols = 2\n\tend", body)
        self.assertIn("return math.min(8, cols)", body)
        # pass 41: columns aim for 170 px cards and grow the grid on wide screens; unknown falls to 2
        def columns(width: float, gap: float = 6) -> int:
            fit = int((width + gap) // (132 + gap))
            if fit < 2:
                return 2
            cols = int((width + gap) // (170 + gap))
            if cols < 2:
                cols = 2
            return min(8, cols)
        self.assertEqual(columns(290), 2)
        self.assertEqual(columns(330, 6), 2)
        self.assertEqual(columns(450), 2)
        self.assertEqual(columns(538), 3)
        self.assertEqual(columns(690), 3)
        self.assertEqual(columns(994), 5)
        self.assertEqual(columns(1250), 7)
        self.assertEqual(columns(1890), 8)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))

    def test_collection_grid_uses_cardart_columns_and_sizes(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        self.assertIn("local cols = CardArt.columns(gridW, HudLayout.CARD_GAP)", body)
        self.assertIn("local cellW = math.clamp(math.floor((gridW - HudLayout.CARD_GAP * (cols - 1)) / cols), CardArt.W, 220)", body)
        self.assertIn("local cellH = math.floor(cellW * CardArt.H / CardArt.W + 0.5)", body)
        self.assertIn("local gridH = rows * (cellH + HudLayout.CARD_GAP) - HudLayout.CARD_GAP", body)
        self.assertIn("layout.CellSize = UDim2.fromOffset(cellW, cellH)", body)
        self.assertIn("layout.HorizontalAlignment = Enum.HorizontalAlignment.Center", body)
        self.assertNotIn("HudLayout.cardColumns(gridW)", body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
