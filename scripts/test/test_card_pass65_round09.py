"""Target 3 rank letter has one source in Roster and CardArt for all 43 girls."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_rank_one_source_43(self) -> None:
        doc = report_text(self)
        roster = read(ROSTER)
        art = read(ART)
        self.assertIn("Roster.rankLetters = { Prism = \"S\", Radiant = \"A\", Lustrous = \"B\", Polished = \"C\", Rough = \"D\" }", roster)
        self.assertIn("function Roster.rankForRarity(rarity)", roster)
        self.assertIn("g.rank = Roster.rankForRarity(g.rarity)", roster)
        self.assertNotIn("g.rank = ({ Prism", roster)
        self.assertIn("function CardArt.rankFor(g)", art)
        self.assertIn("Roster.rankForRarity", between(art, "function CardArt.rankFor(g)", "function CardArt.artMode(g)"))
        self.assertIn("local letter = (Roster.rankForRarity and Roster.rankForRarity(rarity)) or entry.rank", art)
        self.assertEqual(rank_source(), card_rank_map_from_art())
        self.assertEqual(len(rank_source()), 5)
        self.assertEqual(len(report_girls(doc)), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
