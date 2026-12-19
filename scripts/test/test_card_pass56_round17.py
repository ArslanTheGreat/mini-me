"""Pass 56 round 17: findground top comment current existing plinth behavior."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_findground_top_comment_current_existing_plinth_behavior(self) -> None:
        g = read(GROUND)
        head = g[:700]
        self.assertNotIn("Every plinth now gets stone ground under it", head)
        self.assertIn("existing", head)
        self.assertIn("GirlCards", head)


if __name__ == "__main__":
    unittest.main(verbosity=2)
