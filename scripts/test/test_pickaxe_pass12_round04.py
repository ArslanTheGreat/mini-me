"""Pass 12 round 4: PickaxeCarry.attach rejects a pickaxe with a non-BasePart Handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass12Round04Test(unittest.TestCase):
    def test_attach_rejects_non_basepart_handle(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.attach"):code.index("function PickaxeCarry.detach")]
        self.assertIn('local handle = tool:FindFirstChild("Handle")', fn)
        self.assertIn('if not handle or not handle:IsA("BasePart") then', fn)
        self.assertLess(fn.index('if not handle or not handle:IsA("BasePart") then'), fn.index('tool:GetAttribute("GripC0")'))


if __name__ == "__main__":
    unittest.main()
