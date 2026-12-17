"""Pass 15 round 20: PickaxeClient delayed pendingFit rechecks ToolId, Enabled and Handle visibility."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round20Test(unittest.TestCase):
    def test_pending_fit_rechecks_tool_state(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        refresh = code[code.index("local function refresh()"):code.index("local watchedChar = nil")]
        cb = refresh[refresh.index("task.delay(0.5, function()"):]
        self.assertIn("pendingFit[tool] = nil\n\t\t\t\tif fitDone[tool] then\n\t\t\t\t\treturn\n\t\t\t\tend", cb)
        guard = 'if toolId ~= "pickaxe" or tool.Enabled == false or not handle or not handle:IsA("BasePart") then'
        hidden = "if (handle.Transparency or 0) >= 1 or (handle.LocalTransparencyModifier or 0) >= 1 then"
        self.assertIn('local toolId = tool:GetAttribute("ToolId")', cb)
        self.assertIn('local handle = tool:FindFirstChild("Handle")', cb)
        self.assertIn(guard, cb)
        self.assertIn(hidden, cb)
        self.assertLess(cb.index("if fitDone[tool] then"), cb.index('local toolId = tool:GetAttribute("ToolId")'))
        self.assertLess(cb.index(hidden), cb.index("if tool.Parent == char and char.Parent and player.Character == char then"))
        self.assertIn("PickaxeSwing.attach(tool, char)", cb[cb.index("if tool.Parent == char and char.Parent and player.Character == char then"):])
        self.assertNotIn("PickaxeSwing.idle(char)", cb)


if __name__ == "__main__":
    unittest.main()
