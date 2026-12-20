"""Target 2 award value is visible through the same W_EXP path the HUD reads."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_value_visible_hud_path(self) -> None:
        report_text(self)
        wallet = read(WALLET)
        save = read(SAVE)
        hud = read(HUD_CLIENT)
        self.assertIn("local ATTR = { shards = \"W_Shards\", exp = \"W_EXP\", lumen = \"W_Lumen\" }", wallet)
        self.assertIn("player:SetAttribute(ATTR[kind], wallet[kind])", wallet)
        self.assertIn('player:SetAttribute("W_EXP", p.wallet.exp or 0)', save)
        self.assertIn('EXP = { "W_EXP", "BETA_EXP", "EXP" }', hud)
        sources = hud_sources()
        self.assertEqual(sources.get("EXP"), ["W_EXP", "BETA_EXP", "EXP"])
        wallet_model, hud_value = model_take_and_read({}, sources)
        self.assertEqual(hud_value, wallet_model["exp"])
        self.assertEqual(hud_value, 3)

if __name__ == "__main__":
    unittest.main(verbosity=2)
