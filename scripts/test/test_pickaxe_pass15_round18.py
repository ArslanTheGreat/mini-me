"""Pass 15 round 18: PickaxeClient.bindTool attaches an already equipped pickaxe at bind time."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round18Test(unittest.TestCase):
    def test_bind_tool_attaches_already_equipped_pickaxe(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindTool(tool)"):code.index("local function refresh()")]
        guard = "if charNow and tool.Parent == charNow and tool.Enabled ~= false then"
        self.assertIn("local charNow = player.Character", fn)
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):]
        for expected in ("fit(tool)", "equippedChar[tool] = charNow", "PickaxeSwing.attach(tool, charNow)", "PickaxeSwing.idle(charNow)", "PickaxeCarry.attach(tool, charNow)"):
            self.assertIn(expected, block)
        self.assertLess(fn.index("tool.Unequipped:Connect(function()"), fn.index(guard))
        self.assertLess(block.index("fit(tool)"), block.index("equippedChar[tool] = charNow"))
        self.assertLess(block.index("PickaxeSwing.idle(charNow)"), block.index("PickaxeCarry.attach(tool, charNow)"))


if __name__ == "__main__":
    unittest.main()
