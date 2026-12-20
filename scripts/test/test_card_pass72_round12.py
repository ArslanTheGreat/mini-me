"""Target 3 keeps old pass 70 travel hooks and BETA/map mirror while covering all three."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_travel_mirror_and_old_hooks(self) -> None:
        report_text(self)
        src = comp()
        mirror(self, COMP, MAP_COMP)
        self.assertIn("snapCompanionFollow()", src[src.index('workspace:GetAttributeChangedSignal("HG_Zone")'):src.index("-- ---------------------------------------------------------------- the trail")])
        self.assertIn("enforceSingleCards()", src)
        self.assertIn("local MAX_CARDS = 3", src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
