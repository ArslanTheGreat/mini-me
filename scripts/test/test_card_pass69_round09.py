"""Target 2 award path and visible HUD currency label use EXP, not Glimmer."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_award_path_exp_visible(self) -> None:
        report_text(self)
        logic = read(WALLET_LOGIC)
        self.assertIn('WalletLogic.NAMES = { shards = "Shards", exp = "EXP", lumen = "Lumen" }', logic)
        hud = read(HUD_CLIENT)
        self.assertIn('{"EXP","✦",Color3.fromRGB(190,156,245)}', hud.replace(" ", ""))
        self.assertIn('EXP = { "W_EXP", "BETA_EXP", "EXP" }', hud)
        server = read(SERVER)
        award = between(server, "-- Pass 59: first find pays Shards and EXP through the Wallet once.", "function Cards.meet(player: Player, girlId: string)")
        self.assertNotIn("glimmer", award.lower())
        self.assertIn("Roster.walletKeys.exp", award)
        self.assertEqual(hud_sources().get("EXP", [None])[0], "W_EXP")

if __name__ == "__main__":
    unittest.main(verbosity=2)
