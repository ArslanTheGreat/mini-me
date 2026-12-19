"""Pass 53 round 07: a duplicate meet for the same girl returns before push and persist."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, meet_src, DUP_GUARD


class T(unittest.TestCase):
    def test_duplicate_meet_is_noop(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        meet = meet_src(src)
        self.assertIn(DUP_GUARD, meet)
        guard = meet.index(DUP_GUARD)
        self.assertLess(guard, meet.index("s.met[girlId] = true"))
        self.assertLess(guard, meet.index("push(player)"))
        self.assertLess(guard, meet.index("persist(player)"))
        self.assertIn("\t\treturn true\n\tend", meet[guard:guard + len(DUP_GUARD)])


if __name__ == "__main__":
    unittest.main(verbosity=2)
