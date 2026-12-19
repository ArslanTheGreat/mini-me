"""Pass 49 round 10: the detail facts line fits at 14 px on 320-430 px phones."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, text_width, page_metrics, roster_rows


class T(unittest.TestCase):
    def test_facts_line_width(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        self.assertGreaterEqual(size, 14)
        page = src[src.index("function CardArt.page("):]
        self.assertIn('string.format("%s  -  %s  -  %s", familyText, roleText, rarityLabel)', page)
        self.assertIn("facts.TextScaled = false", page)
        self.assertIn("facts.TextSize = CardArt.LINE_SIZE", page)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for view in (320, 360, 375, 390, 414, 430):
            page_w, _ = page_metrics(view)
            for row in rows:
                facts = f"{row['family']}  -  {row['role']}  -  {row['rarity']}"
                self.assertLessEqual(text_width(facts, size, False), page_w * 0.82 + 0.5, (view, facts))


if __name__ == "__main__":
    unittest.main(verbosity=2)
