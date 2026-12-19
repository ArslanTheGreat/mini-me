"""Pass 49 round 06: the rank letter keeps full size inside its 20 x 20 badge, with no 10 px fallback."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, rank_colours, text_width


class T(unittest.TestCase):
    def test_rank_letter_full_size(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        draw = src[src.index("function CardArt.draw("):src.index("function CardArt.page(")]
        self.assertNotIn("heroRank.TextSize = 10", draw)
        self.assertNotIn("if #rank.rank > 1 then", draw)
        self.assertIn('local heroRank = line(data, "Hero rank", 98, 4, 20, 20, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, rank.colour, rank.rank, true)', draw)
        colours = rank_colours(src)
        self.assertEqual(set(colours), {"Rough", "Polished", "Lustrous", "Radiant", "Prism"})
        for letter in ("D", "C", "B", "A", "S"):
            self.assertLessEqual(text_width(letter, size, True), 20.0, letter)


if __name__ == "__main__":
    unittest.main(verbosity=2)
