"""Card Audit Pass 80 round 08: one-screen summary carries the new total, fault, taste and open counts."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round08(self) -> None:
        s = summary()
        self.assertIn("Total decisions: **33**", s)
        self.assertIn("Plain fault fixes: **16**", s)
        self.assertIn("Taste choices: **12**", s)
        self.assertIn("Open decisions needing an answer: **30**", s)
        self.assertIn("No decision needed, fixed (3):** TEXT-ROLE, TEXT-DASH, TEXT-PLACE", s)

if __name__ == "__main__":
    unittest.main(verbosity=2)
