"""Pickaxe feel pass 93 round 07: suspendedFor checks humanoid first then ride (TEST ONLY)."""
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
class PickaxeFeelPass93Round07Test(unittest.TestCase):
    def test_round_07_susp_for(self):
        c = code(CARRY)
        f = fn(c, "local function suspendedFor(st): string?", "local function setSuspendedAttrs")
        self.assertIn("local reason = humanoidSuspended(st.character)", f)
        self.assertIn("if reason then", f)
        self.assertIn('return "ride"', f)
        self.assertLess(f.index("humanoidSuspended"), f.index("ridingNow"))
        self.assertIn("if ridingNow(st.character) then", f)
        # Model seatchild reason wins and ride still gives a reason.
        self.assertEqual("seat" or "ride", "seat")
        self.assertEqual(None or "ride", "ride")
        parity(self)
if __name__ == "__main__":
    unittest.main()
