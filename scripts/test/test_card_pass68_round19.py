"""Pass 68 source chain uses Roster keys and updates old pass 59 exact pins."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_source_chain(self) -> None:
        report_text(self)
        server = read(SERVER)
        self.assertIn("local FIRST_FIND_SHARDS = Roster.firstFindAward.shards", server)
        self.assertIn("local FIRST_FIND_EXP = Roster.firstFindAward.exp", server)
        self.assertIn("Wallet.add(player, Roster.walletKeys.exp, FIRST_FIND_EXP, source)", server)
        p59 = read(Path(__file__).resolve().parent / "test_card_pass59_round03.py")
        self.assertIn("Roster.firstFindAward.exp", p59)
        self.assertIn("Roster.walletKeys.exp", p59)

if __name__ == "__main__":
    unittest.main(verbosity=2)
