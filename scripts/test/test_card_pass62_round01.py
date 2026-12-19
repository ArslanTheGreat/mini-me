"""Pass 62 round 01: every one of the 43 names fits the 76 x 32 card name row at phone width."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_all_43_card_name_rows(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.NAME_FALLBACK = 12", src)
        self.assertIn("CardArt.PHONE_MIN_W = 280", src)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        sizes = (16, 14, 13, 12)
        for w in (PHONE_W, PHONE_WIDE):
            for row in rows:
                name = row["name"]
                self.assertEqual(len(name.split()), 2, name)
                chosen = sizes[-1]
                for size in sizes:
                    lines = wrap_lines(name, 76.0, size, True)
                    widest = max(text_width(word, size, True) for word in name.split())
                    if len(lines) <= 2 and widest <= 76.0 and len(lines) * size * 1.2 <= 32.0:
                        chosen = size
                        break
                lines = wrap_lines(name, 76.0, chosen, True)
                self.assertLessEqual(len(lines), 2, (name, chosen))
                self.assertLessEqual(len(lines) * chosen * 1.2, 32.0, (name, chosen))
                for word in name.split():
                    self.assertLessEqual(text_width(word, chosen, True), 76.0, (name, chosen))

if __name__ == "__main__":
    unittest.main(verbosity=2)
