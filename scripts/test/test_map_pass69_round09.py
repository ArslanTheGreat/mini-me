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


class Pass69Round09(unittest.TestCase):
    def test_round_09(self):
        text = doc()
        for needle in ("| quarry |", "| island-meadow |", "| volcano |", "| annex-hollow |", "| annex-meridian |", "| skyreach |", "| crown-isle |", "| zone-vent |", "| cinder-core |", "| dock-sky-dock |", "| outpost-sky-manta |"):
            self.assertIn(needle, text)
        self.assertIn("50 owned places", text)


if __name__ == "__main__":
    unittest.main()
