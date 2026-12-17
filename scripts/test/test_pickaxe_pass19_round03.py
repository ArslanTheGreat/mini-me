"""Pass 19 round 3: PickaxeCarry.targetFor and attach require a Tool instance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round03Test(unittest.TestCase):
    def test_target_for_and_attach_require_a_tool(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        target = code[code.index("function PickaxeCarry.targetFor(tool, character)"):code.index("local state = nil")]
        attach = code[code.index("function PickaxeCarry.attach(tool, character)"):code.index("function PickaxeCarry.detach(tool, character)")]
        t_guard = 'if not tool:IsA("Tool") then'
        a_guard = 'if not tool or not tool:IsA("Tool") then'
        self.assertIn(t_guard, target)
        self.assertLess(target.index(t_guard), target.index("if tool.Enabled == false then"))
        self.assertIn("return 0", target[target.index(t_guard):])
        self.assertIn(a_guard, attach)
        self.assertLess(attach.index(a_guard), attach.index("if tool.Enabled == false then"))
        self.assertIn("return nil", attach[attach.index(a_guard):])


if __name__ == "__main__":
    unittest.main()
