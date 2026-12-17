"""Pass 16 round 13: PickaxeClient.bindTool skips fit and attach for a hidden Handle in Equipped and already-equipped paths."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round13Test(unittest.TestCase):
    def test_bind_tool_skips_hidden_handle_paths(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindTool(tool)"):code.index("local function refresh()")]
        equip = fn[fn.index('eqConns[tool] = tool.Equipped:Connect(function()'):fn.index('unConns[tool] = tool.Unequipped:Connect(function()')]
        now = fn[fn.index("local charNow = player.Character"):]
        eq_guard = "if not handleEq or not handleEq:IsA(\"BasePart\") or (handleEq.Transparency or 0) >= 1 or (handleEq.LocalTransparencyModifier or 0) >= 1 then"
        now_guard = "if handleNow and handleNow:IsA(\"BasePart\") and (handleNow.Transparency or 0) < 1 and (handleNow.LocalTransparencyModifier or 0) < 1 then"
        self.assertIn(eq_guard, equip)
        self.assertLess(equip.index(eq_guard), equip.index("fit(tool)"))
        self.assertIn(now_guard, now)
        self.assertLess(now.index(now_guard), now.index("fit(tool)"))


if __name__ == "__main__":
    unittest.main()
