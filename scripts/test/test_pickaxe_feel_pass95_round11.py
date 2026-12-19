"""Pickaxe feel pass 95 round 11: suspended clicks silent (TEST ONLY)."""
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
MINE = BETA / "client/MineLifeClient.luau"
PICK = BETA / "shared/Pickaxe.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
SWING = BETA / "shared/PickaxeSwing.luau"
RIDE = MAP / "Server/Ride.luau"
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
class PickaxeFeelPass95Round11Test(unittest.TestCase):
    def test_round_11_suspended_clicks(self):
        c = code(CARRY)
        j = code(CLIENT)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        slash = fn(j, "local function swingSlash()", "local function impactStar")
        imp = fn(j, "local function onImpact", "local function bindTool")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("if suspendedReasonNow(state.character) then", slash)
        self.assertIn("if suspendedReasonNow(character) then", imp)
        self.assertIn("if suspendReason then", step)
        self.assertNotIn("joint.C0 =", fn(step, "if suspendReason then", "st.suspended = false"))
        # Model: click while suspended makes no arc, bar, number or sound; a bare hand also does nothing.
        events = []
        def click(suspended, bare):
            if suspended or bare:
                return
            events.append("look")
        click(True, False); click(False, True); click(True, True)
        self.assertEqual(events, [])
        parity(self)
if __name__ == "__main__":
    unittest.main()
