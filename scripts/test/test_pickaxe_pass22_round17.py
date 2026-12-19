"""Pass 22 round 17: PickaxeLadder.row treats an infinite index as row 1."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function PickaxeLadder.row(index: number)'):code.index('function PickaxeLadder.byKey(key: string)')]
        pos = 0
        at = sl.find('if not n or not (n >= 1) then', pos)
        self.assertNotEqual(-1, at, 'if not n or not (n >= 1) then')
        pos = at + 1
        at = sl.find('if n == math.huge or n == -math.huge then', pos)
        self.assertNotEqual(-1, at, 'if n == math.huge or n == -math.huge then')
        pos = at + 1
        at = sl.find('n = 1', pos)
        self.assertNotEqual(-1, at, 'n = 1')
        pos = at + 1
        at = sl.find('math.clamp(math.floor(n), 1, #PickaxeLadder.rows)', pos)
        self.assertNotEqual(-1, at, 'math.clamp(math.floor(n), 1, #PickaxeLadder.rows)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
