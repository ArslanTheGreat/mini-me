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


class Pass69Round17(unittest.TestCase):
    def test_round_17(self):
        clean = cap("world-map-check.log")
        broken = cap("world-map-broken.log")
        self.assertIn("WORLD MAP CHECK OK", clean)
        self.assertIn("WORLD MAP CHECK FAILED", broken)


if __name__ == "__main__":
    unittest.main()
