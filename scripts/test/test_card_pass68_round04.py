"""Target 2 a take pays the real live exp key through the award."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_take_pays_live_key(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        self.assertEqual(roster_wallet_keys().get("exp"), "exp")
        self.assertEqual(roster_first_find(), {"shards": 25, "exp": 3})
        self.assertIn("local FIRST_FIND_SHARDS = Roster.firstFindAward.shards", server)
        self.assertIn("local FIRST_FIND_EXP = Roster.firstFindAward.exp", server)
        self.assertIn("Wallet.add(player, Roster.walletKeys.shards, FIRST_FIND_SHARDS, source)", server)
        self.assertIn("Wallet.add(player, Roster.walletKeys.exp, FIRST_FIND_EXP, source)", server)
        self.assertEqual(server.count("Wallet.add(player, Roster.walletKeys.exp"), 1)
        sources = hud_sources()
        wallet, hud = model_take_and_read({}, sources)
        self.assertEqual(wallet, {"shards": 25, "exp": 3, "lumen": 0})
        self.assertEqual(hud, 3)
        self.assertIn("real live key", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
