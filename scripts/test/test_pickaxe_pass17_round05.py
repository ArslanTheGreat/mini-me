"""Pass 17 round 5: ToolOwn.gripOnEquip ignores a Tool whose ToolId is no longer pickaxe."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round05Test(unittest.TestCase):
    def test_grip_on_equip_checks_tool_id(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function gripOnEquip(tool, player)"):code.index("local function holders(player)")]
        guard = 'if tool:GetAttribute("ToolId") ~= "pickaxe" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("Pickaxe.grip(tool, char)"))
        delayed = fn[fn.index("task.delay(0.3, function()"):]
        self.assertIn('if char and tool:GetAttribute("ToolId") == "pickaxe" and tool.Parent == char and char.Parent and player.Character == char then', delayed)
        self.assertLess(delayed.index('tool:GetAttribute("ToolId") == "pickaxe"'), delayed.index("Pickaxe.grip(tool, char)"))


if __name__ == "__main__":
    unittest.main()
