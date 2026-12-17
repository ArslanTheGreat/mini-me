"""Pickaxe feel pass 6 round 19: teleport guard resets look and transition state (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round19TeleportStateCleanup(unittest.TestCase):
    def test_teleport_resets_look_and_transition_state(self):
        c = code(CARRY)
        motion = c[c.index("local function motionNow"):c.index("local function feelPose")]
        for s in ("if isFiniteNumber(jumpDist) and jumpDist > teleportDist then",
                  "st.lastTorsoLook = nil", "st.turnLead = 0", "st.runSettle = 0"):
            self.assertIn(s, motion)
        self.assertLess(motion.index("st.lastTorsoLook = nil"), motion.index("if isFiniteNumber(jumpDist) and jumpDist <= teleportDist then"))
        cl = c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")]
        for attr in ("HG_PickCarrySettle", "HG_PickCarryWalkPush", "HG_PickCarryTurnExit", "HG_PickCarryStrafeSettle", "HG_PickCarryBackSettle"):
            self.assertIn(f'character:SetAttribute("{attr}", nil)', cl)
        at = c[c.index("function PickaxeCarry.attach(tool, character)"):c.index("function PickaxeCarry.detach(tool, character)")]
        for field in ("runSettle = 0,", "walkPush = 0,", "lastWalkOn = false,", "turnExit = 0,", "lastTurnSign = 0,", "strafeSettle = 0,", "lastStrafeMag = 0,", "backSettle = 0,"):
            self.assertIn(field, at)
if __name__ == "__main__":
    unittest.main()
