"""Pickaxe feel pass 91 round 02: slash uses phone layout arc floors (TEST ONLY)."""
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
class Pass91Round02(unittest.TestCase):
    def test_round_02(self):
        c = code(CLIENT)
        sl = fn(c, "local function slash", "local function sparks")
        block = sl[sl.index("if phoneNow() then"):sl.index("local span = math.rad(slashSpanDeg)")]
        self.assertIn("slashRadius = math.max(slashRadius, PHONE_LAYOUT.arcRadiusMin)", block)
        self.assertIn("slashThickness = math.max(slashThickness, PHONE_LAYOUT.arcThicknessMin)", block)
        self.assertNotIn("1.8)", block)
        self.assertNotIn("0.20)", block)
        self.assertIn("PHONE_LAYOUT = {", c)
if __name__ == "__main__":
    unittest.main()
