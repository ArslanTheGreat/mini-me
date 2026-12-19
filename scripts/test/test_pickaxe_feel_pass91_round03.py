"""Pickaxe feel pass 91 round 03: flash uses phone layout caps (TEST ONLY)."""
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
class Pass91Round03(unittest.TestCase):
    def test_round_03(self):
        c = code(CLIENT)
        imp = fn(c, "local function impactFrameFlash", "local function shake")
        block = imp[imp.index("if onPhone then"):imp.index("local warm =")]
        for s in ("PHONE_LAYOUT.flashTransparencyMin", "PHONE_LAYOUT.tintBrightnessMax", "PHONE_LAYOUT.tintContrastMax"):
            self.assertIn(s, block)
        for s in ("0.62)", "0.04)", "0.20)"):
            self.assertNotIn(s, block)
        self.assertIn("flashTransparencyMin = 0.62", c)
if __name__ == "__main__":
    unittest.main()
