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


class Pass69Round06(unittest.TestCase):
    def test_round_06(self):
        text = doc()
        for needle in ("(4022, 0.6, 802)", "(4022, 0.6, 816)", "(-7, 1.9, 4)", "(7, 1.9, 4)", "(-7, 1.1, 4)", "(7, 1.1, 4)"):
            self.assertIn(needle, text)
        for src in ("TravelDoors.luau", "Config.luau"):
            self.assertIn(src, text)


if __name__ == "__main__":
    unittest.main()
