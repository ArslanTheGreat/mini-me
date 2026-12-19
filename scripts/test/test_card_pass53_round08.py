"""Pass 53 round 08: two triggers in the same second cannot double print, push or save."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, meet_src, DUP_GUARD


class T(unittest.TestCase):
    def test_same_second_duplicate_meet(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        meet = meet_src(src)
        self.assertEqual(meet.count("push(player)"), 1)
        self.assertEqual(meet.count("persist(player)"), 1)
        self.assertEqual(meet.count("[Cards] met"), 1)
        self.assertIn(DUP_GUARD, meet)
        guard = meet.index(DUP_GUARD)
        print_at = meet.index("[Cards] met")
        self.assertLess(guard, print_at)
        # duplicate call returns at the guard, before the one unlock print
        self.assertIn("\t\treturn true\n\tend", meet[guard:print_at])


if __name__ == "__main__":
    unittest.main(verbosity=2)
