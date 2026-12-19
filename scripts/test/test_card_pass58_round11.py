"""Pass 58 round 11: the family filter chips read Roster.familyCounts when the data table exists."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass58_pin import CLIENT, MAP_CLIENT, read, mirror, count_families_src

class T(unittest.TestCase):
    def test_family_filter_uses_counts(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = count_families_src(src)
        self.assertIn("Roster.familyCounts[name]", block)
        self.assertIn("local knownFamilyTotal = type(Roster.familyCounts) == \"table\" and Roster.familyCounts[name] or nil", block)
        self.assertIn('label = string.format("%s %d", label, familyTotal)', block)
        self.assertIn("local familyTotal = 0", block)

if __name__ == "__main__":
    unittest.main(verbosity=2)
