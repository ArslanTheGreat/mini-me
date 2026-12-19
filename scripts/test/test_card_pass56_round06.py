"""Pass 56 round 06: cardart art table comment names runtime cardartids override."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_cardart_art_table_comment_names_runtime_cardartids_override(self) -> None:
        src = read(ART)
        block = between(src, "-- Every id is 0 today", "CardArt.ART = {")
        self.assertIn("CardArtIds", block)
        self.assertNotIn("at the end of the build", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
