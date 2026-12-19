"""Pass 62 round 20: mirrors, style rules and all 43 fit checks stay intact."""
from __future__ import annotations
import sys, re, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass62_pin import *

class T(unittest.TestCase):
    def test_style_mirrors_and_all_43(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        comp = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertEqual(art.count("TextScaled = true"), 1)
        for body in (art, client, comp):
            for banned in ("rainbow", "halo", "glow", "TweenService", "TweenInfo"):
                self.assertNotIn(banned.lower(), body.lower())
            self.assertNotIn('Instance.new("UITextSizeConstraint")', body)
            for font in re.findall(r"Enum\.Font\.(\w+)", body):
                self.assertTrue(font.startswith("BuilderSans"), font)
        self.assertIn("CardArt.NAME_FALLBACK = 12", art)
        self.assertIn("local function refreshTierCounts()", client)
        self.assertIn("local function enforceSingleCards()", comp)
        self.assertIn("-- Pass 62: a locked card absorbs the tap and opens nothing.", client)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for row in rows:
            self.assertLessEqual(text_width(row["name"], 13, True), 84.0, row["name"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
