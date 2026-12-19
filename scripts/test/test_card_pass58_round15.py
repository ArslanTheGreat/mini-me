"""Pass 58 round 15: an expired pending reveal is dropped and the next queued card is promoted."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, tap_src

class T(unittest.TestCase):
    def test_expired_pending_releases_queue(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        tap = tap_src(src)
        self.assertIn("pending reveal timed out without girl data", tap)
        self.assertLess(tap.index("pendingExpired()"), tap.index("if pendingGirl == nil and #pendingAfter > 0 then"))
        self.assertIn("table.remove(pendingAfter, 1)", tap)
        self.assertIn("announceCard(nextId)", tap)

if __name__ == "__main__":
    unittest.main(verbosity=2)
