"""Pickaxe feel pass 77 round 08: detach clears cancel flags before restore (TEST ONLY)."""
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
class PickaxeFeelPass77Round08Test(unittest.TestCase):
    def test_round_08_detach_clears(self):
        d = fn(code(CARRY), "function PickaxeCarry.detach(", "function PickaxeCarry.reset(")
        self.assertIn("st.wasSwinging = false", d)
        self.assertIn("st.shoulderWake = 0", d)
        self.assertIn("st.returnHold = 0", d)
        self.assertLess(d.index("st.wasSwinging = false"), d.index("restore(st)"))
        self.assertLess(d.index("st.shoulderWake = 0"), d.index("restore(st)"))
        self.assertLess(d.index("st.returnHold = 0"), d.index("restore(st)"))
        self.assertLess(d.index("restore(st)"), d.index("if st.diedConn then"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
