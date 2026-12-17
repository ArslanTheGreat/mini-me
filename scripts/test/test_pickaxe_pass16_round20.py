"""Pass 16 round 20: PickaxeClient Equipped and Unequipped hooks ignore a Tool whose ToolId is no longer pickaxe."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round20Test(unittest.TestCase):
    def test_equip_hooks_ignore_non_pickaxe_tool_id(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindTool(tool)"):code.index("local function refresh()")]
        equip = fn[fn.index('eqConns[tool] = tool.Equipped:Connect(function()'):fn.index('unConns[tool] = tool.Unequipped:Connect(function()')]
        unequip = fn[fn.index('unConns[tool] = tool.Unequipped:Connect(function()'):]
        guard = 'if tool:GetAttribute("ToolId") ~= "pickaxe" then'
        self.assertIn(guard, equip)
        self.assertLess(equip.index(guard), equip.index("local char = player.Character"))
        self.assertLess(equip.index(guard), equip.index("fit(tool)"))
        self.assertIn(guard, unequip)
        self.assertLess(unequip.index(guard), unequip.index("PickaxeSwing.detach(tool, char)"))


if __name__ == "__main__":
    unittest.main()
