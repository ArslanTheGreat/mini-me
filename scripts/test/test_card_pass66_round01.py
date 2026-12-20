"""Target 1 next girl prompt appears at once after the first find is taken."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_next_prompt_immediate_server(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        meet = meet_src(server)
        take = take_src(server)
        ref = refresh_src(server)
        self.assertIn("refreshFindPrompt(player)", meet)
        self.assertLess(meet.index("persist(player)"), meet.index("refreshFindPrompt(player)"))
        self.assertIn("setFindPrompt(player, nil)", take)
        self.assertIn("return Cards.meet(player, girlId)", take)
        self.assertIn("for _, f in ipairs(findSpots) do", ref)
        self.assertIn("setFindPrompt(player, best)", ref)
        self.assertNotIn("watchFinds", ref)
        self.assertIn("without walking away", doc.lower())
        self.assertIn("appears at once", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
