"""Pass 60 round 03: a second find tapped during a reveal keeps the first girl and is queued once."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass60_pin import *

class T(unittest.TestCase):
    def test_second_find_queued_and_tap_guarded(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        announce = between(src, "local function announceCard(girlId)", "local cinemaToken = 0")
        self.assertIn("if pendingGirl == nil or pendingGirl == girlId then", announce)
        self.assertIn("if pendingGirl ~= girlId then", announce)
        self.assertIn("if not table.find(pendingAfter, girlId) then", announce)
        self.assertIn("table.insert(pendingAfter, girlId)", announce)
        tap = between(src, "revealChip.Activated:Connect(function()", "cinema.Activated:Connect(function()")
        self.assertIn("if not revealChip.Visible then\n\t\treturn\n\tend", tap)
        self.assertIn("announceCard(nextId)", end_reveal_src(src))

if __name__ == "__main__":
    unittest.main(verbosity=2)
