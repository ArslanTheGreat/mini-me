"""Pass 22 round 13: PickaxeJuiceClient.onCorePop rejects a non-finite CorePop point."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round13Test(unittest.TestCase):
    def test_round_13(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function onCorePop(at, _rank)'):code.index('pendingCorePops[pendingKey] = true')]
        pos = 0
        at = sl.find('if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z', pos)
        self.assertNotEqual(-1, at, 'if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z')
        pos = at + 1
        at = sl.find('math.abs(at.Z) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'math.abs(at.Z) == math.huge then')
        pos = at + 1
        at = sl.find('local pendingKey = tostring(at.X)', pos)
        self.assertNotEqual(-1, at, 'local pendingKey = tostring(at.X)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
