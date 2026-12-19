"""Pass 53 round 01: the meet trigger has one named 14 stud radius shared by the find watcher."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass53_pin import SERVER, MAP_SERVER, read, mirror, watch_src


class T(unittest.TestCase):
    def test_meet_radius_named_and_used(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        self.assertIn("local MEET_RADIUS = 14", src)
        watch = watch_src(src)
        self.assertIn("(root.Position - f.pos).Magnitude < MEET_RADIUS", watch)
        self.assertNotIn("Magnitude < 14", watch)


if __name__ == "__main__":
    unittest.main(verbosity=2)
