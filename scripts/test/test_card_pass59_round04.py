"""Pass 59 round 04: a repeat find pays no Shards and no EXP."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_repeat_find_pays_nothing(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        meet = meet_src(src)
        guard = meet.index("if s.met[girlId] == true then\n\t\treturn true\n\tend")
        self.assertLess(guard, meet.index("awardFirstFind(player, g)"))
        self.assertEqual(meet.count("awardFirstFind(player, g)"), 1)
        self.assertNotIn("Wallet.add", meet)
        self.assertLess(meet.index("s.met[girlId] = true"), meet.index("awardFirstFind(player, g)"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
