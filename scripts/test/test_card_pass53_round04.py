"""Pass 53 round 04: first meet sets met once, pushes state once and saves once."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, meet_src, DUP_GUARD, STRICT_SAVED


class T(unittest.TestCase):
    def test_first_meet_unlock_order(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        meet = meet_src(src)
        self.assertIn(DUP_GUARD, meet)
        self.assertIn('s.met[girlId] = true', meet)
        self.assertIn('print(string.format("[Cards] met %s at the %s", g.name, g.zoneName))', meet)
        self.assertIn("push(player)", meet)
        self.assertIn("persist(player)", meet)
        self.assertLess(meet.index(DUP_GUARD), meet.index("s.met[girlId] = true"))
        self.assertLess(meet.index("s.met[girlId] = true"), meet.index("push(player)"))
        self.assertLess(meet.index("push(player)"), meet.index("persist(player)"))
        self.assertIn(STRICT_SAVED, src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
