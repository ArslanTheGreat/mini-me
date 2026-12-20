"""Target 2 report records new-zone arrival once each and no walk back from death spot."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_report_target2(self) -> None:
        doc = report_text(self)
        for token in ("Target 2", "respawn", "zone", "once each", "walk", "not walk", "snapCompanionFollow", "CharacterAdded"):
            self.assertIn(token.lower(), doc.lower(), token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
