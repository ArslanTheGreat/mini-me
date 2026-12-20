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


class Pass69Round16(unittest.TestCase):
    def test_round_16(self):
        board = read(ROOT / "BOARD-BUFFY.md")
        start = board.find("### [2026-12-")
        self.assertGreaterEqual(start, 0)
        head = board[start:start+1200]
        self.assertIn("FROM: BUCK", head)
        self.assertIn("WORLD-MAP.md", head)


if __name__ == "__main__":
    unittest.main()
