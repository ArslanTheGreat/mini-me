"""Pass 27 round 9: PickaxeCarry.attach requires a pickaxe ToolId."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round09Test(unittest.TestCase):
    def test_attach_requires_pickaxe_tool_id(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.attach"):code.index("function PickaxeCarry.detach")]
        kind = 'if not tool or not tool:IsA("Tool") then'
        guard = 'if tool:GetAttribute("ToolId") ~= "pickaxe" then'
        enabled = "if tool.Enabled == false then"
        for line in (kind, guard, enabled):
            self.assertIn(line, fn)
        self.assertLess(fn.index(kind), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(enabled))
        self.assertIn("return nil", fn[fn.index(guard):fn.index(enabled)])


if __name__ == "__main__":
    unittest.main()
