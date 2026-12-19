"""Pickaxe feel pass 89 round 18: pool and prune helpers never create instances during a hit (TEST ONLY)."""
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
class PickaxeFeelPass89Round18Test(unittest.TestCase):
    def test_round_18_helpers_no_new(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertNotIn("Instance.new", imp)
        for start in ("local function clearActiveSeamCue", "local function dropSeamCache", "local function pruneSeamCaches", "local function watchSeamStage"):
            blk = fn_next(c, start)
            self.assertNotIn("Instance.new", blk, start)
            self.assertNotIn(":Clone(", blk, start)
        # Model destroy only hides parts (transparency 1), never destroys pool parts.
        pool = fn_next(c, "local function ensurePool()")
        self.assertIn("table.insert(made.rings, { part = ring2, token = 0, tween = nil })", pool)
        self.assertIn("table.insert(made.weakSpots, { part = weak2, token = 0, tween = nil })", pool)
        parity(self)
if __name__ == "__main__":
    unittest.main()
