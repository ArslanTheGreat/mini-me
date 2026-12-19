"""Target 2 drawn fallback carries the right rank colour for every rarity and all 43 girls."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_drawn_fallback_rank_colour(self) -> None:
        art = read(ART)
        doc = report_text(self)
        ranks = card_rank_map()
        colours = card_rank_colours()
        self.assertEqual(ranks, {"Rough": "D", "Polished": "C", "Lustrous": "B", "Radiant": "A", "Prism": "S"})
        self.assertEqual(set(colours), set(ranks))
        self.assertIn("local rank = RANK[rarityKey] or RANK.Rough", art)
        self.assertIn("rank.colour", art)
        girls = report_girls(doc)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for row in rows:
            line = girls[row["id"]]
            self.assertIn("rank colour " + expected_rank_colour(row["rarity"]), line)
            self.assertIn(row["rarity"], line)

if __name__ == "__main__":
    unittest.main(verbosity=2)
