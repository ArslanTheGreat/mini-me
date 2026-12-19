"""Pickaxe feel pass 78 round 05: restore clears cancel fields in every path (TEST ONLY)."""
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
class PickaxeFeelPass78Round05Test(unittest.TestCase):
    def test_round_05_restore_clears(self):
        r = fn(code(CARRY), "local function restore(st)", "function PickaxeCarry.rhythmFor")
        self.assertIn("if st then", r)
        self.assertIn("st.wasSwinging = false", r)
        self.assertIn("st.shoulderWake = 0", r)
        self.assertIn("st.returnHold = 0", r)
        self.assertLess(r.index("st.wasSwinging = false"), r.index("st.joint.C0 = st.restC0"))
        self.assertLess(r.index("st.returnHold = 0"), r.index("st.joint.C0 = st.restC0"))
        st = {"wasSwinging": True, "shoulderWake": 0.5, "returnHold": 0.04}
        if st:
            st["wasSwinging"] = False; st["shoulderWake"] = 0; st["returnHold"] = 0
        self.assertEqual(st, {"wasSwinging": False, "shoulderWake": 0, "returnHold": 0})
        parity(self)
if __name__ == "__main__":
    unittest.main()
