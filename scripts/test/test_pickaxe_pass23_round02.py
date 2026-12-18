"""Pass 23 round 2: Pickaxe.build refuses a non-finite template Handle Size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass23Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local handle = template and template:Clone() or fallbackHandle()'):code.index('local c0, c1 = Pickaxe.gripFrames(handle)')]
        pos = 0
        at = sl.find('local builtSize = handle.Size', pos)
        self.assertNotEqual(-1, at, 'local builtSize = handle.Size')
        pos = at + 1
        at = sl.find('local builtLongest = math.max(builtSize.X, builtSize.Y, builtSize.Z)', pos)
        self.assertNotEqual(-1, at, 'local builtLongest = math.max(builtSize.X, builtSize.Y, builtSize.Z)')
        pos = at + 1
        at = sl.find('if builtLongest ~= builtLongest or math.abs(builtLongest) == math.huge or builtLongest <= 0 then', pos)
        self.assertNotEqual(-1, at, 'if builtLongest ~= builtLongest or math.abs(builtLongest) == math.huge or builtLongest <= 0 then')
        pos = at + 1
        at = sl.find('return nil', pos)
        self.assertNotEqual(-1, at, 'return nil')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
