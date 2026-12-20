"""Target 4 Roster walletKeys has exactly shards exp lumen and firstFindAward has no lumen."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_roster_three_keys(self) -> None:
        report_text(self)
        self.assertEqual(roster_wallet_keys(), {"shards": "shards", "exp": "exp", "lumen": "lumen"})
        self.assertEqual(roster_first_find(), {"shards": 25, "exp": 3})
        self.assertNotIn("lumen", read(ROSTER).split("Roster.firstFindAward = {", 1)[1].split("}", 1)[0])

if __name__ == "__main__":
    unittest.main(verbosity=2)
