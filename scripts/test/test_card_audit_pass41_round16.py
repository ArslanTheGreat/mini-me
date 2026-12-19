"""Card audit pass 41 round 16: statText measures against the 108 px hero stat row."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import ART, read


class T(unittest.TestCase):
    def test_stat_text_uses_hero_width(self) -> None:
        src = read(ART)
        self.assertIn("CardArt.HERO_STAT_W = 108", src)
        block = src[src.index("local function statText(level: number, bondPercent: number): string"):src.index("CardArt.statText = statText")]
        self.assertIn("local statW = CardArt.HERO_STAT_W or CardArt.STAT.w", block)
        self.assertIn('if ok and typeof(bounds) == "Vector2" and bounds.X <= statW then', block)
        draw = src[src.index("function CardArt.draw(parent, g, opts)"):src.index("function CardArt.page(parent, g, opts)")]
        self.assertIn('line(data, "Hero stats", 10, 69, 108, 13', draw)


if __name__ == "__main__":
    unittest.main(verbosity=2)
