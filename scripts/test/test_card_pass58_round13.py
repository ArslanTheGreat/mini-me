"""Pass 58 round 13: pending reveals carry a finite TTL stamp so a missing girl cannot hold the chip forever."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, announce_src

class T(unittest.TestCase):
    def test_pending_ttl_stamped(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("local PENDING_TTL = 8", src)
        self.assertIn("local pendingSince = nil", src)
        self.assertIn("local function pendingExpired()", src)
        self.assertIn("pendingSince = os.clock()", announce_src(src))

if __name__ == "__main__":
    unittest.main(verbosity=2)
