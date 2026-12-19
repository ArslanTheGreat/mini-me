"""Pickaxe feel pass 75 round 10: R6 joint C0 only, no Transform, R15 or extra parts (TEST ONLY)."""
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
class PickaxeFeelPass75Round10Test(unittest.TestCase):
    def test_round_10_r6_c0_only(self):
        c = code(CARRY)
        j = code(JUICE)
        cl = code(CLIENT)
        sw = code(BETA / "shared/PickaxeSwing.luau")
        for src in (c, cl, sw):
            self.assertNotIn(".Transform", src)
            self.assertNotIn("R15", src)
        self.assertIn("trail = false", j)
        self.assertIn("aura = false", j)
        self.assertIn("flash = false", j)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", c)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", c)
        for banned in ("Trail", "Aura", "Attachment"):
            self.assertNotIn("Instance.new(\"" + banned, cl)
            self.assertNotIn("Instance.new(\"" + banned, c)
        parity(self)

if __name__ == "__main__":
    unittest.main()
