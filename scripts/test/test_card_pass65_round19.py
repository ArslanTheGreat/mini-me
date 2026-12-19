"""Target 3 rank letter in Roster drives CardArt RANK, page and world find label."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_letter_one_source_chain(self) -> None:
        doc = report_text(self)
        roster = read(ROSTER)
        art = read(ART)
        server = read(SERVER)
        truth = read(TRUTH)
        self.assertIn("Roster.rankLetters", roster)
        self.assertIn("g.rank = Roster.rankForRarity(g.rarity)", roster)
        self.assertIn("for rarity, entry in pairs(RANK) do", art)
        self.assertIn("entry.rank = letter", art)
        self.assertIn("rank = f.girl.rank", server)
        self.assertIn("tostring(f.rank", truth)
        self.assertIn("function Cards.finds()", server)
        self.assertIn("rank = f.girl.rank", between(server, "function Cards.finds()", "-- Pass 79"))
        self.assertIn("one source for the letter", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
