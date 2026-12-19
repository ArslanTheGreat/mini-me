"""Pass 49 round 07: every rank letter contrasts on the dark badge and stays readable at 320 px."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, rank_colours, contrast, grid_cell


class T(unittest.TestCase):
    def test_rank_badge_contrast_and_phone_size(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        title = (42, 36, 32)
        rarity = (25, 22, 20)
        self.assertGreaterEqual(size, 14)
        self.assertGreaterEqual(size * grid_cell(320) / 132.0, 14.0)
        for name, colour in rank_colours(src).items():
            self.assertGreaterEqual(contrast(colour, title), 4.5, name)
            self.assertGreaterEqual(contrast(colour, rarity), 4.5, name)
        draw = src[src.index("function CardArt.draw("):src.index("function CardArt.page(")]
        self.assertIn("heroRank.BackgroundColor3 = TITLE_BAR_INK", draw)
        page = src[src.index("function CardArt.page("):]
        self.assertIn("pageRankText.TextSize = CardArt.LINE_SIZE", page)
        self.assertIn('local pageRank = frame(page, "Page rank badge", UDim2.fromScale(0.72, 0.21), UDim2.fromScale(0.21, 0.09), RARITY_BAR_INK)', page)
        self.assertIn('local pageRankText = text(pageRank, "Rank letter", { x = 0.05, y = 0.05, w = 0.9, h = 0.9 }, Enum.Font.BuilderSansExtraBold, rank.colour, rank.rank)', page)


if __name__ == "__main__":
    unittest.main(verbosity=2)
