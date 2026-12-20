"""Target 1 glimmer only survives as legacy migration, not as a live currency."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_glimmer_legacy_only(self) -> None:
        doc = report_text(self)
        save = read(SAVE)
        wallet = read(WALLET)
        self.assertIn("-- 2026-12-19: migrate an old Glimmer balance into EXP once. Never error on junk.", save)
        self.assertIn("local old = p.wallet.glimmer", save)
        self.assertIn("p.wallet.exp = math.floor(old)", save)
        self.assertIn("local legacyG = p.glimmer", wallet)
        self.assertIn("local old = p.wallet.glimmer", wallet)
        self.assertIn("p.wallet.exp = math.floor(old)", wallet)
        for path in (WALLET, SAVE, HUD_CLIENT, WALLET_LOGIC):
            self.assertNotIn("W_Glimmer", read(path))
        self.assertIn("glimmer no longer exists as an active currency", doc.lower())
        self.assertIn("save.luau", doc.lower())
        self.assertIn("wallet.luau", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
