"""Pickaxe feel pass 7 round 18: respawn reset clears stale carry attributes (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round18RespawnCleanup(unittest.TestCase):
    def test_reset_clears_attributes_without_state_and_new_fields(self):
        c = code(CARRY)
        rst = c[c.index("function PickaxeCarry.reset()"):c.index("player.CharacterRemoving:Connect")]
        for s in ("local current = player.Character", "clearAttributes(current, nil)",
                  'if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then',
                  "clearAttributes(current, child)"):
            self.assertIn(s, rst)
        self.assertLess(rst.index("state = nil"), rst.index("local current = player.Character"))
        self.assertIn("PickaxeCarry.reset()", c[c.index("player.CharacterRemoving:Connect"):])
        self.assertIn("PickaxeCarry.reset()", c[c.index("player.CharacterAdded:Connect"):])
        cl = c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")]
        for attr in ("HG_PickCarryRunPush", "HG_PickCarryStrafePush", "HG_PickCarryTurnStart", "HG_PickCarryWalkStop"):
            self.assertIn(f'character:SetAttribute("{attr}", nil)', cl)
        at = c[c.index("function PickaxeCarry.attach(tool, character)"):c.index("function PickaxeCarry.detach(tool, character)")]
        for field in ("runPush = 0,", "lastRunOn = false,", "strafePush = 0,", "lastStrafeOn = false,", "turnStart = 0,", "lastTurnOn = false,", "walkStop = 0,", "lastWalkMag = 0,"):
            self.assertIn(field, at)
if __name__ == "__main__":
    unittest.main()
