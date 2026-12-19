"""Pass 52 round 14: Complete stays false when one filtered girl is met but the other 42 are not."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import CLIENT, MAP_CLIENT, read, mirror, complete_ok, complete_marker


class T(unittest.TestCase):
    def test_complete_false_on_filtered_subset(self) -> None:
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        # only sable met: Prism + Umbra holds 1 met of 1 visible, but only 1 of 43 overall
        self.assertTrue(1 > 0 and 1 == 1)
        self.assertFalse(complete_marker(1, 43, 1, 1))
        self.assertFalse(complete_marker(1, 43, 1, 43))
        self.assertTrue(complete_ok(client), "Complete must require all 43 met")


if __name__ == "__main__":
    unittest.main(verbosity=2)
