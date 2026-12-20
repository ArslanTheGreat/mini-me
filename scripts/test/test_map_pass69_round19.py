import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs" / "WORLD-MAP.md"
CAP = ROOT / "captures" / "map-audit-pass69"
CHECKER = ROOT / "scripts" / "test" / "world_map_check.py"

def read(path):
    return Path(path).read_text(encoding="utf-8") if Path(path).exists() else ""

def doc():
    return read(DOC)

def cap(name):
    return read(CAP / name)


class Pass69Round19(unittest.TestCase):
    def test_round_19(self):
        ledger = read(ROOT / "docs" / "PROOF-LEDGER.md")
        self.assertEqual(ledger.count("| map pass 69 |"), 20)
        self.assertIn("map pass 69 | 20 |", ledger)


if __name__ == "__main__":
    unittest.main()
