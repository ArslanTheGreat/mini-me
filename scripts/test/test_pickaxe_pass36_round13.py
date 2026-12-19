"""Pass 36 round 13: MineLife.startBatBites refuses a non-BasePart root"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round13Test(unittest.TestCase):
    def test_round_13_bat_root(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function startBatBites()"):code.index("local started = false")]
        guard = 'if root and not root:IsA("BasePart") then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local root = ch and ch:FindFirstChild(\"HumanoidRootPart\")"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("root.Position - c.model:GetPivot().Position"))
        block = fn[fn.index(guard):fn.index("root.Position - c.model:GetPivot().Position")]
        self.assertIn("root = nil", block)


if __name__ == "__main__":
    unittest.main()
