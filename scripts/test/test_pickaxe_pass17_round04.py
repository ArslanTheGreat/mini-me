"""Pass 17 round 4: PickaxeClient.bindTool Equipped hook skips a disabled pickaxe."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round04Test(unittest.TestCase):
    def test_equipped_hook_skips_disabled_tool(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        bind = code[code.index("local function bindTool(tool)"):code.index("local noticeMutedUntil = 0")]
        equip = bind[bind.index("eqConns[tool] = tool.Equipped:Connect(function()"):bind.index("unConns[tool] = tool.Unequipped:Connect(function()")]
        guard = "if tool.Enabled == false then"
        self.assertIn(guard, equip)
        self.assertLess(equip.index(guard), equip.index("local char = player.Character"))
        self.assertLess(equip.index(guard), equip.index("fit(tool)"))


if __name__ == "__main__":
    unittest.main()
