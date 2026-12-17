"""Pickaxe feel pass 5 round 19: teleport guard and pass 5 attribute cleanup (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round19TeleportCleanup(unittest.TestCase):
    def test_teleport_guard_and_pass5_cleanup(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.TELEPORT_DIST = 60", c)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("local teleportDist = tonumber(PickaxeCarry.TELEPORT_DIST) or 60",
                  "local jumpDist = math.sqrt(dx * dx + dy * dy + dz * dz)",
                  "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist then"):
            self.assertIn(s, motion)
        cl = c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")]
        for attr in ("HG_PickCarryShift", "HG_PickCarryTurnLead", "HG_PickCarryFlip", "HG_PickCarryLandBoost", "HG_PickCarryBackStart", "HG_PickCarryLean", "HG_PickCarrySwingLift"):
            self.assertIn(f'character:SetAttribute("{attr}", nil)', cl)
        at = c[c.index("function PickaxeCarry.attach(tool, character)"):c.index("function PickaxeCarry.detach(tool, character)")]
        for field in ("shift = 0,", "turnLead = 0,", "strafeFlip = 0,", "backStart = 0,", "swingLean = 0,", "swingLift = 0,", "landBoost = 1,", "fallSpeed = 0,"):
            self.assertIn(field, at)
if __name__ == "__main__":
    unittest.main()
