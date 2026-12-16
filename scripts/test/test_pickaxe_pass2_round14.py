"""Pass 2 round 14: PickaxeSwing.attach accepts only a real pickaxe Tool with a BasePart Handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SWING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau"


class PickaxePass2Round14Test(unittest.TestCase):
    def test_attach_validates_pickaxe_tool_and_handle(self) -> None:
        code = SWING.read_text(encoding="utf-8")
        fn = code[code.index("function PickaxeSwing.attach(tool, character)"):code.index("function PickaxeSwing.detach(_tool, character)")]
        self.assertIn('tool:GetAttribute("ToolId") ~= "pickaxe"', fn)
        self.assertIn('local handle = tool:FindFirstChild("Handle")', fn)
        self.assertIn('if not handle or not handle:IsA("BasePart") then', fn)
        self.assertIn("return nil", fn)
        self.assertLess(fn.index('tool:GetAttribute("ToolId") ~= "pickaxe"'), fn.index("local joint = r6JointOf"))


if __name__ == "__main__":
    unittest.main()
