"""Target 3 world find labels use the same name and rank source as card face and page."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_world_label_matches_card_page(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        truth = read(TRUTH)
        art = read(ART)
        self.assertIn('label.Text = g.name .. "  -  " .. g.rank .. " " .. g.rarity', server)
        self.assertIn("rank = f.girl.rank", server)
        self.assertIn("rarity = f.girl.rarity", server)
        self.assertIn('local heroName = line(data, "Hero name"', art)
        self.assertIn('local heroRank = line(data, "Hero rank"', art)
        self.assertIn('local pageRankText = text(pageRank, "Rank letter"', art)
        self.assertIn('heading.Text = string.gsub(type(g.name) == "string" and g.name or tostring(g.name or ""), "%c+", " ")', art)
        self.assertIn('f.name .. "  -  " .. tostring(f.rank or "?") .. " " .. tostring(f.rarity or "?")', truth)
        self.assertIn("world find label", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
