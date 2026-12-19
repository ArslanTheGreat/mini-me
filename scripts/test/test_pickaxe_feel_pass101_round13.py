"""Pickaxe feel pass 101 round 13: teleport or zone clears swing motion but keeps stowed carry pose (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass101Round13Test(unittest.TestCase):
    def test_round_13_teleport_motion(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_101", ct)
        self.assertIn("FEEL_PASS_101", jt)
        t = block(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist")
        for field in ("st.drop = 0", "st.swingLean = 0", "st.swingLift = 0", "st.pace = 0", "st.run = 0", "st.strafe = 0", "st.back = 0", "st.turn = 0", "st.pivot = 0", "st.accel = 0", "st.lastSpeed = nil"):
            self.assertIn(field, t)
        self.assertNotIn("st.weight = 0", t)
        self.assertNotIn("st.tierKey = nil", t)
        self.assertLess(t.index("st.lastSpeed = nil"), t.index("character:SetAttribute(\"HG_PickSwingReset\""))
        parity(self)
if __name__ == "__main__":
    unittest.main()
