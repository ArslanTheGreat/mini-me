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


class Pass69Round07(unittest.TestCase):
    def test_round_07(self):
        text = doc()
        for needle in ("Wellmouth <-> Hollow Lanterns", "Wellmouth <-> Lost Meridian", "Hollow Lanterns <-> Lost Meridian", "CooldownSeconds = 8", "arrivalHold = 1.5", "attempts = 5", "retryDelay = 1", "floodDelay = 15", "settleDelay = 6"):
            self.assertIn(needle, text)


if __name__ == "__main__":
    unittest.main()
