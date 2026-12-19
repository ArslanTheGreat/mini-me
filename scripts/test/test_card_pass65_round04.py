"""Target 2 nearest prompt only: watchFinds chooses the nearest un-met girl in radius."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_watch_nearest_only(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        watch = watch_src(server)
        self.assertIn("local zone = Roster.zones[f.girl.zone]", watch)
        self.assertIn("if zone and zone.built and s.met[f.girl.id] ~= true and (root.Position - f.pos).Magnitude < MEET_RADIUS then", watch)
        self.assertIn("local dist = (root.Position - f.pos).Magnitude", watch)
        self.assertIn("if dist < bestDist then", watch)
        self.assertIn("best = f", watch)
        self.assertIn("bestDist = dist", watch)
        self.assertIn("setFindPrompt(player, best)", watch)
        self.assertNotIn("Cards.meet(", watch)
        self.assertNotIn("for _, f in ipairs(findSpots) do\n\t\t\t\t\t\tCards.meet", watch)
        for token in ("nearest", "one at a time", "no prompt for two"):
            self.assertIn(token, doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
