"""Card audit pass 41 round 02: partyKey dedupes and caps the party at three."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import COMP, read


class T(unittest.TestCase):
    def test_party_key_unique_and_capped(self) -> None:
        src = read(COMP)
        block = src[src.index("local function partyKey()"):src.index("local function tableOf(value)")]
        self.assertIn("local seen = {}", block)
        self.assertIn("if type(id) == \"string\" and not seen[id] and #parts < MAX_CARDS then", block)
        self.assertIn("seen[id] = true", block)
        self.assertIn("table.insert(parts, id)", block)
        self.assertIn("local MAX_CARDS = 3", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
