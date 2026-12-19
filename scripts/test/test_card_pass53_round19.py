"""Pass 53 round 19: duplicate meet fires no repeated Changed event or unlock spam."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, meet_src, between, DUP_GUARD


class T(unittest.TestCase):
    def test_no_repeated_changed_or_unlock_spam(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        meet = meet_src(src)
        self.assertIn(DUP_GUARD, meet)
        guard = meet.index(DUP_GUARD)
        push_at = meet.index("push(player)")
        self.assertLess(guard, push_at)
        changed = between(meet, DUP_GUARD, "s.met[girlId] = true")
        self.assertNotIn("changedEvent", changed)
        self.assertIn("return true", changed)
        push = between(src, "local function push(player)", "function Cards.snapshot(player)")
        self.assertEqual(push.count("changedEvent:FireClient(player, Cards.state(player))"), 1)
        self.assertIn("if changedEvent then", push)


if __name__ == "__main__":
    unittest.main(verbosity=2)
