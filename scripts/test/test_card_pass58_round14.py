"""Pass 58 round 14: a tap clears the pending timer on a real start and expires an old stuck pending card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, tap_src

class T(unittest.TestCase):
    def test_tap_clears_or_expires_pending(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        tap = tap_src(src)
        for token in ("if started == true then\n\t\tpendingSince = nil\n\tend", "if pendingGirl ~= nil and pendingExpired() then", "pendingSince = nil"):
            self.assertIn(token, tap, token)
        self.assertLess(tap.index("if started == false then"), tap.index("pendingExpired()"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
