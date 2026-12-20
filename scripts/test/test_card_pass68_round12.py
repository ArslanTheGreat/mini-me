"""Target 4 drift guard passes on the real tree and fails on any mismatch."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_drift_guard_catches_mismatch(self) -> None:
        report_text(self)
        import card_pass68_guard as guard
        self.assertEqual(guard.errors(), [])
        bad_hud = guard.snapshot()
        bad_hud["hud"] = bad_hud["hud"].replace('EXP = { "W_EXP", "BETA_EXP", "EXP" }', 'EXP = { "W_Glimmer", "BETA_EXP", "EXP" }')
        self.assertTrue(guard.errors(bad_hud))
        bad_roster = guard.snapshot()
        bad_roster["roster"] = bad_roster["roster"].replace('Roster.walletKeys = { shards = "shards", exp = "exp", lumen = "lumen" }', 'Roster.walletKeys = { shards = "shards", exp = "glimmer", lumen = "lumen" }')
        self.assertTrue(guard.errors(bad_roster))
        bad_save = guard.snapshot()
        bad_save["save"] = bad_save["save"].replace('player:SetAttribute("W_EXP", p.wallet.exp or 0)', 'player:SetAttribute("W_Glimmer", p.wallet.exp or 0)')
        self.assertTrue(guard.errors(bad_save))
        bad_server = guard.snapshot()
        bad_server["server"] = bad_server["server"].replace("Wallet.add(player, Roster.walletKeys.exp, FIRST_FIND_EXP, source)", 'Wallet.add(player, "glimmer", FIRST_FIND_EXP, source)')
        self.assertTrue(guard.errors(bad_server))

if __name__ == "__main__":
    unittest.main(verbosity=2)
