"""Target 4 guard fails if any of the three keys is renamed on award, logic, wallet, save or HUD."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_guard_catches_three_key_renames(self) -> None:
        report_text(self)
        import card_pass68_guard as guard
        cases = []
        t = guard.snapshot()
        t["roster"] = t["roster"].replace('lumen = "lumen"', 'lumen = "glow"')
        cases.append(t)
        t = guard.snapshot()
        t["logic"] = t["logic"].replace('{ "shards", "exp", "lumen" }', '{ "shards", "exp", "glow" }')
        cases.append(t)
        t = guard.snapshot()
        t["wallet"] = t["wallet"].replace('lumen = "W_Lumen"', 'lumen = "W_Glow"')
        cases.append(t)
        t = guard.snapshot()
        t["save"] = t["save"].replace('player:SetAttribute("W_Lumen", p.wallet.lumen or 0)', 'player:SetAttribute("W_Glow", p.wallet.lumen or 0)')
        cases.append(t)
        t = guard.snapshot()
        t["hud"] = t["hud"].replace('Lumen = { "W_Lumen", "BETA_Lumen", "Lumen" }', 'Lumen = { "W_Glow", "BETA_Lumen", "Lumen" }')
        cases.append(t)
        for i, bad in enumerate(cases):
            self.assertTrue(guard.errors(bad), f"case {i} should drift")

if __name__ == "__main__":
    unittest.main(verbosity=2)
