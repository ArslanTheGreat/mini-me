"""Pass 63 round 17: a valid asset path is required before a picture is shown."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_has_picture_checks_path(self) -> None:
        art = read(ART)
        has = between(art, "function CardArt.hasPicture(g)", "-- true when her painted card")
        self.assertIn("return CardArt.artId(g) ~= 0", has)
        self.assertIn("CardArt.artAssetPathFor(g)", has)
        self.assertIn('== ""', has)
        self.assertIn("local function artAssetPathFor(g)", art)
        doc = report_text(self)
        self.assertIn("missing or invalid art path", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
