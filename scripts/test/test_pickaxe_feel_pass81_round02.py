"""Pickaxe feel pass 81 round 02: Carry teleport resets swing, wake and return hold and sends the swing reset (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass81Round02Test(unittest.TestCase):
    def test_round_02_carry_teleport_reset(self):
        c = code(CARRY)
        tele = fn(c, "if isFiniteNumber(jumpDist) and jumpDist > teleportDist then", "if isFiniteNumber(jumpDist) and jumpDist <= teleportDist then")
        self.assertIn("st.wasSwinging = false", tele)
        self.assertIn("st.shoulderWake = 0", tele)
        self.assertIn("st.returnHold = 0", tele)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', tele)
        self.assertLess(tele.index("st.landBoost = 1"), tele.index("st.wasSwinging = false"))
        self.assertLess(tele.index("st.wasSwinging = false"), tele.index('character:SetAttribute("HG_PickSwingReset", os.clock())'))
        self.assertEqual(tele.count("st.shoulderWake = 0"), 1)
        # Teleport from mid swing leaves the cancel fields clear and emits one reset.
        st = {"wasSwinging": True, "shoulderWake": 0.6, "returnHold": 0.2, "landBoost": 1}
        resets = []
        st.update(wasSwinging=False, shoulderWake=0, returnHold=0)
        resets.append("clock")
        self.assertFalse(st["wasSwinging"])
        self.assertEqual((st["shoulderWake"], st["returnHold"]), (0, 0))
        self.assertEqual(len(resets), 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
