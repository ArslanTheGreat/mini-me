"""Pass 59 round 07: a cold-boot find waits for a real profile and never reads cards from a non-table profile."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_saved_waits_for_real_profile(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        saved = saved_src(src)
        self.assertIn("local profile = Save.profile(player)", saved)
        self.assertIn("if type(profile) ~= \"table\" then\n\t\treturn nil, Save\n\tend", saved)
        self.assertLess(saved.index("local profile = Save.profile(player)"), saved.index("if type(profile) ~= \"table\" then"))
        self.assertLess(saved.index("if type(profile) ~= \"table\" then"), saved.index("profile.cards"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
