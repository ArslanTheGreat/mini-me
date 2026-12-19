"""Target 2 rank letter on card matches the rank on the card and the world find label for all 43."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_rank_letter_card_and_world_label(self) -> None:
        art = read(ART)
        server = read(SERVER)
        doc = report_text(self)
        roster_rank = roster_rank_map()
        letters = roster_rank_letters()
        cards = card_rank_map()
        self.assertIn("Roster.rankLetters = {", read(ROSTER))
        self.assertIn("function Roster.rankForRarity(rarity)", read(ROSTER))
        self.assertEqual(letters, roster_rank)
        self.assertEqual(cards, roster_rank)
        self.assertIn('root:SetAttribute("Rank", rank.rank)', art)
        self.assertIn('local heroRank = line(data, "Hero rank"', art)
        self.assertIn('local pageRankText = text(pageRank, "Rank letter"', art)
        self.assertIn("function CardArt.rankFor(g)", art)
        self.assertIn("Roster.rankForRarity", between(art, "function CardArt.rankFor(g)", "function CardArt.artMode(g)"))
        self.assertIn('label.Text = g.name .. "  -  " .. g.rank .. " " .. g.rarity', server)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        girls = report_girls(doc)
        for row in rows:
            letter = roster_rank[row["rarity"]]
            self.assertIn(f"| {letter} |", girls[row["id"]])
        self.assertIn("world find label", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
