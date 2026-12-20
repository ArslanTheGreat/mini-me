"""Target 4 Roster holds the one currency key source and GirlCards award uses it."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_one_key_source(self) -> None:
        doc = report_text(self)
        self.assertEqual(roster_wallet_keys(), {"shards": "shards", "exp": "exp", "lumen": "lumen"})
        self.assertEqual(roster_first_find(), {"shards": 25, "exp": 3})
        server = read(SERVER)
        award = between(server, "-- Pass 59: first find pays Shards and EXP through the Wallet once.", "function Cards.meet(player: Player, girlId: string)")
        self.assertIn("Wallet.add(player, Roster.walletKeys.shards, FIRST_FIND_SHARDS, source)", award)
        self.assertIn("Wallet.add(player, Roster.walletKeys.exp, FIRST_FIND_EXP, source)", award)
        self.assertNotIn('Wallet.add(player, "exp"', award)
        self.assertNotIn('Wallet.add(player, "shards"', award)
        self.assertGreater(award.lower().count("roster.walletkeys"), 0)
        self.assertIn("one source", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
