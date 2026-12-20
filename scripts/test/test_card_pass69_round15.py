"""Target 4 drift guard covers all three keys shards exp lumen across award, wallet, save and HUD."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_guard_covers_three_keys(self) -> None:
        report_text(self)
        import card_pass68_guard as guard
        self.assertEqual(guard.errors(), [])
        src = read(Path(__file__).resolve().parent / "card_pass68_guard.py")
        for token in ("Roster.walletKeys", "Roster.firstFindAward", "shards", "exp", "lumen",
                      "W_Shards", "W_EXP", "W_Lumen", "BETA_Shards", "BETA_Shards",
                      "BETA_Lumen", "Glimmer"):
            self.assertIn(token, src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
