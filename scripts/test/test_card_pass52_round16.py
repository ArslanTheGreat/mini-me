"""Pass 52 round 16: Complete shows on the unfiltered 43 / 43 view and on non-empty fully met filters."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import CLIENT, MAP_CLIENT, read, mirror, complete_ok, complete_marker


class T(unittest.TestCase):
    def test_complete_true_when_all_43_met(self) -> None:
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertTrue(complete_marker(43, 43, 43, 43))
        self.assertTrue(complete_marker(43, 43, 2, 2))
        self.assertFalse(complete_marker(43, 43, 0, 0))
        self.assertTrue(complete_ok(client), "Complete must require all 43 met")


if __name__ == "__main__":
    unittest.main(verbosity=2)
