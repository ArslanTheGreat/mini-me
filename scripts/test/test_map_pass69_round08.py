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


class Pass69Round08(unittest.TestCase):
    def test_round_08(self):
        text = doc()
        for needle in ("(4000, 3.5, 812)", "(0, 0.5, 18)", "(0, -160, 444)", "(-420, 40, 30)", "(0, 0.6, 0)", "(0, 0.6, 4)"):
            self.assertIn(needle, text)
        for src in ("ServerGuard.luau", "default.project.json", "HollowLanterns.luau", "LostMeridian.luau"):
            self.assertIn(src, text)


if __name__ == "__main__":
    unittest.main()
