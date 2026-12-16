"""Pass 2 round 15: MineLifeClient resets the swing pattern only for pickaxe tools."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau"


class PickaxePass2Round15Test(unittest.TestCase):
    def test_equip_reset_gated_to_pickaxe(self) -> None:
        code = CLIENT.read_text(encoding="utf-8")
        hook = code[code.index("local function hookTool(tool: Instance)"):code.index("local bpConn = nil")]
        equip = hook[hook.index("asTool.Equipped:Connect(function()"):hook.index("asTool.Unequipped:Connect(function()")]
        unequip = hook[hook.index("asTool.Unequipped:Connect(function()"):hook.index('print(string.format("[Swing] tool hooked')]
        guard = 'if tool:GetAttribute("ToolId") ~= "pickaxe" then\n\t\t\treturn\n\t\tend'
        self.assertIn(guard, equip)
        self.assertIn(guard, unequip)
        self.assertLess(equip.index(guard), equip.index("PickaxeClip.patternReset(pattern)"))
        self.assertLess(unequip.index(guard), unequip.index("PickaxeClip.patternReset(pattern)"))


if __name__ == "__main__":
    unittest.main()
