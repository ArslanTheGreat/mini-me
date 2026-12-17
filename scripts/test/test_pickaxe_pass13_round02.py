"""Pass 13 round 2: PickaxeCarry requires the Handle to stay inside its pickaxe Tool."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round02Test(unittest.TestCase):
    def test_handle_must_stay_in_tool(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        tf = code[code.index("function PickaxeCarry.targetFor"):code.index("local state = nil")]
        self.assertIn("if handle.Parent ~= tool then", tf)
        self.assertLess(tf.index("if handle.Parent ~= tool then"), tf.index("local hum = character:FindFirstChildOfClass"))
        attach = code[code.index("function PickaxeCarry.attach"):code.index("function PickaxeCarry.detach")]
        self.assertIn("if handle.Parent ~= tool then", attach)
        self.assertLess(attach.index("if handle.Parent ~= tool then"), attach.index("local attr = tool:GetAttribute(\"GripC0\")"))
        res = code[code.index("local function resolve(st)"):code.index("function PickaxeCarry.step")]
        self.assertIn("if handle.Parent ~= tool then", res)
        self.assertLess(res.index("if handle.Parent ~= tool then"), res.index("local arm = character:FindFirstChild(\"Right Arm\")"))


if __name__ == "__main__":
    unittest.main()
