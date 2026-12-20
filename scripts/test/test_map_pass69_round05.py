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


class Pass69Round05(unittest.TestCase):
    def test_round_05(self):
        text = doc()
        for value in ("SkyWind", "ForestBirds", "0.2", "0.06", "INDOOR_RADIUS = 12", "FADE_SECONDS = 0.8"):
            self.assertIn(value, text)


if __name__ == "__main__":
    unittest.main()
