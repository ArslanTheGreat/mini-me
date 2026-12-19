"""Pass 57 round 01: a second reveal in the same frame stays queued behind the first."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import CLIENT, MAP_CLIENT, read, mirror, between

class T(unittest.TestCase):
    def test_reveal_queue_preserves_second(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local pendingAfter = {}", src)
        announce = between(src, "local function announceCard(girlId)", "local cinemaToken = 0")
        self.assertIn("if pendingGirl == nil or pendingGirl == girlId then", announce)
        self.assertIn("table.insert(pendingAfter, girlId)", announce)
        self.assertIn("pendingGirl = girlId", announce)
        self.assertLess(announce.index("pendingGirl = girlId"), announce.index("table.insert(pendingAfter, girlId)"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
