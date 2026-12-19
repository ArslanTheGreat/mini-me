"""Pass 59 round 01: a duplicate find returns before the award and keeps one persist per real find."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_duplicate_find_guard_before_award(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        meet = meet_src(src)
        guard = "\tif s.met[girlId] == true then\n\t\treturn true\n\tend"
        self.assertIn(guard, meet)
        self.assertIn("awardFirstFind(player, g)", meet)
        self.assertLess(meet.index(guard), meet.index("awardFirstFind(player, g)"))
        self.assertEqual(meet.count("awardFirstFind(player, g)"), 1)
        self.assertEqual(meet.count("persist(player)"), 1)
        self.assertLess(meet.index("awardFirstFind(player, g)"), meet.index("persist(player)"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
