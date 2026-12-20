"""Pass 59 round 03: a first find pays 3 EXP through the Wallet once."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_first_find_pays_exp_once(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("local FIRST_FIND_EXP = Roster.firstFindAward.exp", src)
        award = award_src(src)
        self.assertIn('Wallet.add(player, Roster.walletKeys.exp, FIRST_FIND_EXP, source)', award)
        self.assertEqual(award.count('Wallet.add(player, Roster.walletKeys.exp'), 1)
        self.assertIn("awardFirstFind(player, g)", meet_src(src))

if __name__ == "__main__":
    unittest.main(verbosity=2)
