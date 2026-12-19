"""Pass 60 round 05: a second find cannot count or award the same girl twice on the server."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_server_duplicate_find_guard(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        meet = meet_src(src)
        guard = "if s.met[girlId] == true then\n\t\treturn true\n\tend"
        self.assertIn(guard, meet)
        self.assertLess(meet.index(guard), meet.index("awardFirstFind(player, g)"))
        self.assertEqual(meet.count("awardFirstFind(player, g)"), 1)
        self.assertEqual(meet.count("persist(player)"), 1)
        self.assertIn("announceCard(nextId)", end_reveal_src(read(CLIENT)))

if __name__ == "__main__":
    unittest.main(verbosity=2)
