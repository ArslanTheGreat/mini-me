"""Pickaxe feel pass 91 round 09: dead slashFrame field removed (TEST ONLY)."""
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
class Pass91Round09(unittest.TestCase):
    def test_round_09(self):
        c = code(CLIENT)
        self.assertNotIn("state.slashFrame", c)
        self.assertNotIn("slashFrame = nil,", c)
        self.assertIn("state.swingSlashDone = true", c)
        self.assertIn('runFx("slash", slash, at, profileNow().glow)', c)
        self.assertNotIn("state.slashFrame = swingFrameNow(state.character)", c)
        self.assertIn("local FEEL_PASS_91 = 91", c)
if __name__ == "__main__":
    unittest.main()
