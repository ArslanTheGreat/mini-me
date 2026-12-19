"""Pass 53 round 09: two players meeting the same girl keep separate state with no shared duplicate."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import between
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, meet_src, DUP_GUARD, STRICT_SAVED


class T(unittest.TestCase):
    def test_two_players_meet_same_girl(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        meet = meet_src(src)
        self.assertIn("local s = of(player)", meet)
        self.assertIn(DUP_GUARD, meet)
        self.assertIn(STRICT_SAVED, src)
        # each player has an independent saved met table keyed by roster id
        self.assertIn("local met, bond, mode, revealed = {}, {}, {}, {}", between(src, "local function saved(player)", "local function of(player)"))
        self.assertIn("met[STARTER] = true", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
