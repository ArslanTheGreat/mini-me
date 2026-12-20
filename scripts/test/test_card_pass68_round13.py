"""Target 4 drift guard covers award, wallet, save and HUD currency name agreement."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_guard_scope(self) -> None:
        doc = report_text(self)
        self.assertTrue((Path(__file__).resolve().parent / "card_pass68_guard.py").is_file())
        guard_src = read(Path(__file__).resolve().parent / "card_pass68_guard.py")
        for token in ("Roster.walletKeys", "Roster.firstFindAward", "WalletLogic.KINDS", "W_EXP", "p.wallet.glimmer", "HUD CHIP_SOURCE EXP"):
            self.assertIn(token, guard_src)
        self.assertIn("drift guard", doc.lower())
        self.assertIn("never disagree", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
