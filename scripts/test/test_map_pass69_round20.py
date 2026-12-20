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


class Pass69Round20(unittest.TestCase):
    def test_round_20(self):
        for i in range(1, 21):
            d = CAP / f"round-{i:02d}"
            for name in ("report.md", "evidence.json", "checks.log"):
                self.assertTrue((d / name).exists(), f"round {i} {name} missing")
        self.assertIn("TEST ONLY", doc())


if __name__ == "__main__":
    unittest.main()
