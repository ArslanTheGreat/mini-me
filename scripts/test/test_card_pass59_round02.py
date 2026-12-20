"""Pass 59 round 02: a first find pays 25 Shards through the Wallet once."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_first_find_pays_shards_once(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("local FIRST_FIND_SHARDS = Roster.firstFindAward.shards", src)
        award = award_src(src)
        self.assertIn('Wallet.add(player, Roster.walletKeys.shards, FIRST_FIND_SHARDS, source)', award)
        self.assertLess(award.index("local source = \"first find \" .. tostring(g.id)"), award.index('Wallet.add(player, Roster.walletKeys.shards'))
        self.assertEqual(meet_src(src).count("awardFirstFind(player, g)"), 1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
