"""Card Audit Pass 80 round 17: fixed rows say what was fixed and the four open rows stay taste choices."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round17(self) -> None:
        role = section("TEXT-ROLE")
        self.assertIn("title case", role)
        self.assertIn("Cutter", role)
        dash = section("TEXT-DASH")
        self.assertIn("two-space dash", dash)
        place = section("TEXT-PLACE")
        self.assertIn("Ability", place)
        self.assertIn("No ability recorded.", place)
        self.assertIn("marks for locked", place)
        self.assertIn("words for missing", place)
        for lab in ("TEXT-CASE", "TEXT-BOND", "TEXT-HINT", "TEXT-HERIT"):
            s = section(lab)
            self.assertIn("**Recommendation:**", s)
            self.assertNotIn("No decision needed, fixed", s, lab)

if __name__ == "__main__":
    unittest.main(verbosity=2)
