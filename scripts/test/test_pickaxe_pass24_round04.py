"""Pass 24 round 4: Pickaxe.grip refuses a non-Tool instance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round04Test(unittest.TestCase):
    def test_grip_requires_a_tool(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        start = code.index("function Pickaxe.grip(tool, character)")
        sl = code[start:code.index("local existing = hand:FindFirstChild(\"HGGrip\")", start)]
        parent = "if tool.Parent ~= character then"
        guard = 'if not tool:IsA("Tool") then'
        hand = 'local hand = character:FindFirstChild("Right Arm")'
        self.assertIn(parent, sl)
        self.assertIn(guard, sl)
        self.assertIn(hand, sl)
        pos = sl.index(guard)
        self.assertIn("return nil", sl[pos:sl.index(hand, pos)])
        self.assertLess(sl.index(parent), pos)
        self.assertLess(pos, sl.index(hand))


if __name__ == "__main__":
    unittest.main()
