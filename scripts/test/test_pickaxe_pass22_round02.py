"""Pass 22 round 2: Pickaxe.fit sanitizes a non-finite fallback Head Size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function Pickaxe.fit(tool)'):code.index('function Pickaxe.tierFor(pick)')]
        pos = 0
        at = sl.find('local head = tool:FindFirstChild("Head")', pos)
        self.assertNotEqual(-1, at, 'local head = tool:FindFirstChild("Head")')
        pos = at + 1
        at = sl.find('local headLongest = math.max(head.Size.X, head.Size.Y, head.Size.Z)', pos)
        self.assertNotEqual(-1, at, 'local headLongest = math.max(head.Size.X, head.Size.Y, head.Size.Z)')
        pos = at + 1
        at = sl.find('if headLongest == headLongest and math.abs(headLongest) ~= math.huge and headLongest > 0 then', pos)
        self.assertNotEqual(-1, at, 'if headLongest == headLongest and math.abs(headLongest) ~= math.huge and headLongest > 0 then')
        pos = at + 1
        at = sl.find('headSpan = headLongest', pos)
        self.assertNotEqual(-1, at, 'headSpan = headLongest')
        pos = at + 1
        at = sl.find('tool:SetAttribute("HeadSpanStuds", headSpan)', pos)
        self.assertNotEqual(-1, at, 'tool:SetAttribute("HeadSpanStuds", headSpan)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
