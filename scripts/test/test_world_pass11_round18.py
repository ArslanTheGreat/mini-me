"""World pass 11 round 18: SprintBar.update refuses non-number, non-string stamina attributes.

Fresh fault: HG_Stamina and HG_StaminaSeconds went straight to tonumber, so a boolean, table or
Instance attribute errored the render-step update before the HUD could fall back.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "SprintBar.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "SprintBar.luau"


class T(unittest.TestCase):
    def test_update_checks_attribute_types_before_tonumber(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function update()"):s.index("RunService.RenderStepped")]
            self.assertIn('local rawStamina = player:GetAttribute("HG_Stamina")', block, str(p))
            self.assertIn('local rawSeconds = player:GetAttribute("HG_StaminaSeconds")', block, str(p))
            self.assertIn('(type(rawStamina) == "number" or type(rawStamina) == "string")', block, str(p))
            self.assertIn('(type(rawSeconds) == "number" or type(rawSeconds) == "string")', block, str(p))
            self.assertIn('local value = finiteNumber(tonumber(player:GetAttribute("HG_Stamina")), 1)', block, str(p))
            self.assertIn('local seconds = finiteNumber(tonumber(player:GetAttribute("HG_StaminaSeconds")), value * MAX_SECONDS)', block, str(p))
            self.assertIn("seconds = value * MAX_SECONDS", block, str(p))
            self.assertIn("value = 1", block, str(p))
            self.assertLess(block.index('local rawStamina = player:GetAttribute("HG_Stamina")'), block.index('local value = finiteNumber(tonumber(player:GetAttribute("HG_Stamina")), 1)'), str(p))
            self.assertLess(block.index('local rawSeconds = player:GetAttribute("HG_StaminaSeconds")'), block.index('local seconds = finiteNumber(tonumber(player:GetAttribute("HG_StaminaSeconds")), value * MAX_SECONDS)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
