"""Pass 22 round 3: PickaxeSwing.measure ignores a non-finite Handle Size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        sl = code[code.index('local function measure(character, state, label: string)'):code.index('local writerBound = false')]
        pos = 0
        at = sl.find('local size = (handle :: BasePart).Size', pos)
        self.assertNotEqual(-1, at, 'local size = (handle :: BasePart).Size')
        pos = at + 1
        at = sl.find('if size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z', pos)
        self.assertNotEqual(-1, at, 'if size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z')
        pos = at + 1
        at = sl.find('or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then', pos)
        self.assertNotEqual(-1, at, 'or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then')
        pos = at + 1
        at = sl.find('return', pos)
        self.assertNotEqual(-1, at, 'return')
        pos = at + 1
        at = sl.find('local headEnd = (handle :: BasePart).CFrame', pos)
        self.assertNotEqual(-1, at, 'local headEnd = (handle :: BasePart).CFrame')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
