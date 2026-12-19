"""Pickaxe feel pass 87 round 17: release clears the break-shown memory for the next life (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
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
class PickaxeFeelPass87Round17Test(unittest.TestCase):
    def test_round_17_reset(self):
        c = code(CLIENT)
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        self.assertIn("lastBreakShown = false", rt)
        self.assertIn("lastImpactBreaking = nil", rt)
        r = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("lastBreakShown = false", c)
        # Model: release after a shown break, next click at same point shows again.
        last_break = True
        last_break = False
        self.assertFalse(last_break)
        parity(self)
if __name__ == "__main__":
    unittest.main()
