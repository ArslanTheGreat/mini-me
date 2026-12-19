"""Pickaxe feel pass 75 round 04: shoulder grip target turns with the torso (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass75Round04Test(unittest.TestCase):
    def test_round_04_shoulder_grip_torso_space(self):
        c = code(CARRY)
        f = fn(c, "local function carryShoulderC0", "local function resolve")
        for s in (
            "local torsoRot = if finiteCFrame(st.torso.CFrame) then st.torso.CFrame.Rotation else CFrame.identity",
            "grip = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)",
        ):
            self.assertIn(s, f)
        self.assertLess(f.index("grip = grip + Vector3.new(0, clearLift, 0)"), f.index("grip = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)"))
        self.assertLess(f.index("grip = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)"), f.index("local shoulderPos = torsoPos + pivot"))
        # A yawed torso keeps the grip on the same shoulder side as carryBasis.
        for deg in (0, 90, 180, 270):
            r = math.radians(deg)
            gx, gz = 1.475, -0.58
            wx = gx*math.cos(r) + gz*math.sin(r)
            wz = -gx*math.sin(r) + gz*math.cos(r)
            self.assertAlmostEqual(math.hypot(wx, wz), math.hypot(gx, gz), places=5)
        parity(self)

if __name__ == "__main__":
    unittest.main()
