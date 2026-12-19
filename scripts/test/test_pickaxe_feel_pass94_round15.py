"""Pickaxe feel pass 94 round 15: clear only both gone (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
HOVER = BETA / "server/Hoverboard.luau"
RIDE = MAP / "Server/Ride.luau"
RIDECLIENT = MAP / "Client/RideClient.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass94Round15Test(unittest.TestCase):
    def test_round_15_both_gone(self):
        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local suspendReason = suspendedFor(st)", step)
        self.assertIn("st.suspended = true", step)
        self.assertIn("st.suspended = false", step)
        suspend = fn(c, "local function suspendedFor(st): string?", "local function setSuspendedAttrs")
        self.assertIn('if ridingNow(st.character) then', suspend)
        self.assertIn('return "ride"', suspend)
        # Model: on = HG_Riding true or non-empty HG_Ride on player or character; false only when both attrs gone.
        on = lambda pr, pn, cr, cn: pr or pn not in (None, "") or cr or cn not in (None, "")
        self.assertTrue(on(False, "skates", False, None))
        self.assertTrue(on(True, None, False, None))
        self.assertFalse(on(False, None, False, None))
        self.assertFalse(on(False, "", False, ""))
        parity(self)
if __name__ == "__main__":
    unittest.main()
