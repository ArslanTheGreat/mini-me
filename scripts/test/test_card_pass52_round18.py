"""Pass 52 round 18: Complete stays false when only Prism (2 of 43) is fully met."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import CLIENT, MAP_CLIENT, read, mirror, complete_ok, complete_marker


class T(unittest.TestCase):
    def test_complete_false_before_all_43(self) -> None:
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertFalse(complete_marker(2, 43, 2, 2))
        self.assertFalse(complete_marker(2, 43, 2, 43))
        self.assertTrue(complete_ok(client), "Complete must require all 43 met")


if __name__ == "__main__":
    unittest.main(verbosity=2)
