"""Target 4 card award never touches lumen and guard rejects a lumen award."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_award_never_touches_lumen(self) -> None:
        report_text(self)
        award = roster_first_find()
        self.assertEqual(award, {"shards": 25, "exp": 3})
        self.assertNotIn("lumen", award)
        wallet = {"shards": 0, "exp": 0, "lumen": 7}
        after = model_award(wallet, award)
        self.assertEqual(after, {"shards": 25, "exp": 3, "lumen": 7})
        import card_pass68_guard as guard
        t = guard.snapshot()
        t["server"] = t["server"].replace(
            "return Wallet.add(player, Roster.walletKeys.exp, FIRST_FIND_EXP, source)",
            "return Wallet.add(player, Roster.walletKeys.lumen, FIRST_FIND_EXP, source)")
        self.assertTrue(guard.errors(t))

if __name__ == "__main__":
    unittest.main(verbosity=2)
