"""Pass 18 round 2: PickaxeClient.bindTool rejects a NaN Handle transparency in Equipped and pending fit."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round02Test(unittest.TestCase):
    def test_bind_tool_rejects_non_finite_transparency(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        bind = code[code.index("local function bindTool(tool)"):code.index("local function refresh()")]
        equip = bind[bind.index("eqConns[tool] = tool.Equipped:Connect(function()"):bind.index("unConns[tool] = tool.Unequipped:Connect(function()")]
        refresh = code[code.index("local function refresh()"):code.index("local watchedChar = nil")]
        pending = refresh[refresh.index("task.delay(0.5, function()"):]
        eq_old = "if not handleEq or not handleEq:IsA(\"BasePart\") or (handleEq.Transparency or 0) >= 1 or (handleEq.LocalTransparencyModifier or 0) >= 1 then"
        eq_guard = "if type(handleEq.Transparency) ~= \"number\" or handleEq.Transparency ~= handleEq.Transparency or type(handleEq.LocalTransparencyModifier) ~= \"number\" or handleEq.LocalTransparencyModifier ~= handleEq.LocalTransparencyModifier then"
        self.assertIn(eq_old, equip)
        self.assertIn(eq_guard, equip)
        self.assertLess(equip.index(eq_old), equip.index(eq_guard))
        self.assertLess(equip.index(eq_guard), equip.index("fit(tool)"))
        self.assertIn("return", equip[equip.index(eq_guard):])
        p_old = "if (handle.Transparency or 0) >= 1 or (handle.LocalTransparencyModifier or 0) >= 1 then"
        p_guard = "if type(handle.Transparency) ~= \"number\" or handle.Transparency ~= handle.Transparency or type(handle.LocalTransparencyModifier) ~= \"number\" or handle.LocalTransparencyModifier ~= handle.LocalTransparencyModifier then"
        self.assertIn(p_old, pending)
        self.assertIn(p_guard, pending)
        self.assertLess(pending.index(p_old), pending.index(p_guard))
        self.assertLess(pending.index(p_guard), pending.index("if tool.Parent == char and char.Parent and player.Character == char then"))
        self.assertIn("return", pending[pending.index(p_guard):])


if __name__ == "__main__":
    unittest.main()
