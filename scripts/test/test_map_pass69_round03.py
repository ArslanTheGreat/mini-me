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


class Pass69Round03(unittest.TestCase):
    def test_round_03(self):
        text = doc()
        for bed in ("wind", "drip", "rumble", "PickaxeSwing", "PickaxeImpact", "VeinBreak"):
            self.assertIn(bed, text)
        for value in ("0.14/0.11/0.08/0.05", "0.02/0.055/0.09/0.125", "0.02/0.06/0.10/0.14"):
            self.assertIn(value, text)


if __name__ == "__main__":
    unittest.main()
