"""Pass 57 round 09: a pending reveal is kept when its girl data is not loaded yet."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import CLIENT, MAP_CLIENT, read, mirror, between

class T(unittest.TestCase):
    def test_tap_keeps_pending_until_ready(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        play = between(src, "playReveal = function(girlId)", "revealChip.Activated:Connect")
        self.assertIn("if not girl then\n\t\treturn false\n\tend", play)
        tap = between(src, "revealChip.Activated:Connect(function()", "-- Tapping anywhere on the full-screen reveal")
        self.assertIn("started = playReveal(id)", tap)
        self.assertIn("if started == false then\n\t\t\tpendingGirl = id\n\t\tend", tap)
        self.assertIn("if pendingGirl == nil and #pendingAfter > 0 then", tap)

if __name__ == "__main__":
    unittest.main(verbosity=2)
