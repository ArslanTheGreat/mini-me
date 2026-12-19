"""Pass 57 round 02: a duplicate reveal for the same pending girl is ignored once."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import CLIENT, MAP_CLIENT, read, mirror, between

class T(unittest.TestCase):
    def test_duplicate_pending_reveal_ignored(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        announce = between(src, "local function announceCard(girlId)", "local cinemaToken = 0")
        self.assertIn("if not table.find(pendingAfter, girlId) then", announce)
        self.assertEqual(announce.count("table.insert(pendingAfter, girlId)"), 1)
        self.assertIn("pendingGirl == girlId", announce)

if __name__ == "__main__":
    unittest.main(verbosity=2)
