"""Pass 58 round 16: a new reveal clears an expired front pending card before it takes the chip slot."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, announce_src

class T(unittest.TestCase):
    def test_announce_clears_expired_front(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        announce = announce_src(src)
        clear = "if pendingExpired() then\n\t\tpendingGirl = nil\n\t\tpendingSince = nil\n\tend"
        self.assertIn(clear, announce)
        self.assertLess(announce.index(clear), announce.index("if pendingGirl == nil or pendingGirl == girlId then"))
        self.assertIn("pendingSince = os.clock()", announce)

if __name__ == "__main__":
    unittest.main(verbosity=2)
