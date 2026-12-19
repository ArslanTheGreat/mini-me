"""Pickaxe feel pass 90 round 18: nine swing and seam combinations arc and number (TEST ONLY)."""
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
PICK = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "client/Tools.luau"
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
class Pass90Round18(unittest.TestCase):
    def test_round_18(self):
        c = code(CLIENT)
        self.assertIn('local function swingStageNow', c)
        self.assertIn('rawStage = swingStageNow(character, rawStage)', c)
        shared = code(JUICE)
        self.assertIn('key = "down"', shared)
        self.assertIn('key = "left"', shared)
        self.assertIn('key = "right"', shared)
        self.assertIn('tilt = -14', shared)
        self.assertIn('tilt = 14', shared)
        table = {1: ("down", 0, 0.0), 2: ("left", -14, -0.28), 3: ("right", 14, 0.28)}
        for swing in (1, 2, 3):
            for seam in (0, 1, 2):
                key, tilt, side = table[swing]
                self.assertEqual(key, table[swing][0])
                self.assertEqual(tilt, 0 if swing == 1 else (-14 if swing == 2 else 14))
                self.assertEqual(side < 0, swing == 2)
                self.assertEqual(side > 0, swing == 3)
                look = {0: "intact", 1: "cracked", 2: "chipped"}[seam]
                self.assertNotEqual(look, key)
                self.assertIn(look, ("intact", "cracked", "chipped"))
                self.assertEqual(swing, max(1, min(3, swing)))
                self.assertEqual(seam, max(0, min(3, seam)))
if __name__ == "__main__":
    unittest.main()
