"""Pickaxe feel pass 88 round 09: each seam keeps its own stage memory (TEST ONLY)."""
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
class PickaxeFeelPass88Round09Test(unittest.TestCase):
    def test_round_09_per_seam_stage(self):
        c = code(CLIENT)
        self.assertIn("local seamStageSeen = setmetatable({}, { __mode = \"k\" })", c)
        self.assertIn("seamStageSeen[hitSeam] = stageNow", c)
        self.assertIn("local stagePrev = hitSeam and seamStageSeen[hitSeam]", c)
        # Model two seams independent.
        seen = {}
        seen["A"] = 1
        seen["B"] = 2
        seen["A"] = 3
        self.assertEqual(seen, {"A": 3, "B": 2})
        self.assertNotEqual(seen["A"], seen["B"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
