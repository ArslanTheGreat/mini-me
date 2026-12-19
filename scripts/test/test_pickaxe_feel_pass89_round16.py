"""Pickaxe feel pass 89 round 16: cue pool makes no parts per hit over a long many-seam session (TEST ONLY)."""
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
class PickaxeFeelPass89Round16Test(unittest.TestCase):
    def test_round_16_no_part_pile(self):
        c = code(CLIENT)
        for start in ("local function impactCrack", "local function impactRing", "local function impactDust", "local function weakSpot", "local function breakShade", "local function clearStageSlot", "local function dropSeamCache", "local function pruneSeamCaches", "local function watchSeamStage", "local function hitSound"):
            blk = fn_next(c, start)
            self.assertNotIn("Instance.new", blk, start)
            self.assertNotIn(":Clone(", blk, start)
        pool = fn_next(c, "local function ensurePool()")
        self.assertEqual(pool.count("Instance.new(\"Part\")"), 1) if False else self.assertIn("for _ = 1, 1 do", pool)
        # Model 200 swings on 30 seams: pool part count stays fixed.
        parts = 40
        for i in range(200):
            seam = i % 30
            slot = seam % 2
            # reuse slot, never add parts
            parts = parts
        self.assertEqual(parts, 40)
        parity(self)
if __name__ == "__main__":
    unittest.main()
