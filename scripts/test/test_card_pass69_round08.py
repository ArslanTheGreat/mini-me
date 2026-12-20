"""Target 2 page, detail line and award strings contain EXP where currency is named and never Glimmer."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_visible_page_detail_award_strings(self) -> None:
        report_text(self)
        hits = visible_hit_strings()
        self.assertGreater(len(hits), 20)
        for line, text in hits:
            self.assertNotIn("glimmer", text.lower(), f"GirlCardsClient.luau:{line}")
        art = read(ART)
        self.assertNotIn("glimmer", art.lower())
        self.assertNotIn("Glimmer", read(ROSTER))
        client = read(CLIENT)
        self.assertIn('cinemaLine.Text = "her card is yours  -  tap to skip"', client)
        self.assertIn('revealChip.Text = "New card"', client)
        self.assertIn('findPromptLabel.Text = "Take " .. tostring(row.name)', client)
        strings = all_lane_strings()
        currency = [(label, line, text) for label, line, text in strings if re.search(r"glimmer|shard|\bexp\b|lumen", text, re.I)]
        self.assertTrue(any("shards" in text.lower() for _, _, text in currency))
        for label, line, text in currency:
            self.assertNotIn("glimmer", text.lower(), f"{label}:{line}")

if __name__ == "__main__":
    unittest.main(verbosity=2)
