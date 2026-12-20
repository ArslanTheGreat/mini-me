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


class Pass69Round04(unittest.TestCase):
    def test_round_04(self):
        text = doc()
        for value in ("ocean", "sonar", "WaterLap", "ReefPulse", "0.12", "0.042", "0.18", "0.063", "0.24", "0.084"):
            self.assertIn(value, text)


if __name__ == "__main__":
    unittest.main()
