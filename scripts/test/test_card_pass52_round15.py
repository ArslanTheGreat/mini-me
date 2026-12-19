"""Pass 52 round 15: Complete never shows on a filtered empty tab, even when all 43 are met."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import CLIENT, MAP_CLIENT, read, mirror, complete_ok, complete_marker


class T(unittest.TestCase):
    def test_complete_false_on_empty_tab(self) -> None:
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        # Prism + Ember has zero girls
        self.assertFalse(complete_marker(0, 43, 0, 0))
        self.assertFalse(complete_marker(43, 43, 0, 0))
        self.assertFalse(complete_marker(0, 0, 0, 0))
        self.assertTrue(complete_ok(client), "Complete must require all 43 met")


if __name__ == "__main__":
    unittest.main(verbosity=2)
