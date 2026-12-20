"""Target 4 meet persists before prompt refresh and PlayerRemoving uses full server persist."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_take_save_order(self) -> None:
        report_text(self)
        server = read(SERVER)
        meet = meet_src(server)
        self.assertIn("awardFirstFind(player, g)", meet)
        self.assertIn("push(player)", meet)
        self.assertIn("persist(player)", meet)
        self.assertLess(meet.index("awardFirstFind(player, g)"), meet.index("persist(player)"))
        self.assertLess(meet.index("persist(player)"), meet.index("refreshFindPrompt(player)"))
        block = player_removing_src(server)
        self.assertIn("pcall(persist, player)", block)
        self.assertIn("Save.push", between(server, "local function persist(player)", "local revealEvent")),
        self.assertIn("Save.save(player)", between(server, "local function persist(player)", "local revealEvent"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
