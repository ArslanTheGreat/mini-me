"""Pass 22 round 9: MiningService.cores replaces a non-table saved cores value."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round09Test(unittest.TestCase):
    def test_round_09(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function MiningService.cores(player)'):code.index('function MiningService.isFull(player)')]
        pos = 0
        at = sl.find('if list ~= nil and type(list) ~= "table" then', pos)
        self.assertNotEqual(-1, at, 'if list ~= nil and type(list) ~= "table" then')
        pos = at + 1
        at = sl.find('list = nil', pos)
        self.assertNotEqual(-1, at, 'list = nil')
        pos = at + 1
        at = sl.find('if type(list) ~= "table" then', pos)
        self.assertNotEqual(-1, at, 'if type(list) ~= "table" then')
        pos = at + 1
        at = sl.find('list = {}', pos)
        self.assertNotEqual(-1, at, 'list = {}')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
