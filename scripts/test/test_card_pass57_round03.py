"""Pass 57 round 03: tapping the reveal chip advances to the next queued card."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import CLIENT, MAP_CLIENT, read, mirror, between

class T(unittest.TestCase):
    def test_chip_tap_advances_queue(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        tap = between(src, "revealChip.Activated:Connect(function()", "-- Tapping anywhere on the full-screen reveal")
        self.assertIn("table.remove(pendingAfter, 1)", tap)
        self.assertIn("announceCard(nextId)", tap)
        self.assertIn("syncRevealChip()", tap)

if __name__ == "__main__":
    unittest.main(verbosity=2)
