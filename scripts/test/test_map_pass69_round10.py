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


class Pass69Round10(unittest.TestCase):
    def test_round_10(self):
        text = doc()
        for needle in ("(14, -160, 436)", "(-434, 40, 22)", "(-26, -160, 442)", "(26, -160, 442)", "(-446, 40, 30)", "(-394, 40, 30)", "Cutting House bench", "(4148, 8.4, 764)", "Cinder/submerged border", "(1420, 0, 0)"):
            self.assertIn(needle, text)


if __name__ == "__main__":
    unittest.main()
