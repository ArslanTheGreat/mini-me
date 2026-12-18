"""Pass 26 round 1: Pickaxe.gripFrames refuses a non-Instance Handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.gripFrames(handle, hand)"):code.index("local function meshTemplate(record)")]
        for line in ['if typeof(handle) ~= "Instance" then', 'return CFrame.identity, CFrame.identity']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(handle) ~= "Instance" then')
        self.assertLess(guard, fn.index('if not handle or not handle:IsA("BasePart") then'))
        block = fn[guard:fn.index('if not handle or not handle:IsA("BasePart") then')]
        self.assertIn('return CFrame.identity, CFrame.identity', block)


if __name__ == "__main__":
    unittest.main()
