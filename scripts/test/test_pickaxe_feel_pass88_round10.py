"""Pickaxe feel pass 88 round 10: two cue slots exist for rings, cracks, weak spots and shades (TEST ONLY)."""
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
class PickaxeFeelPass88Round10Test(unittest.TestCase):
    def test_round_10_two_slots(self):
        c = code(CLIENT)
        pool = fn_next(c, "local function ensurePool()")
        self.assertIn("for _ = 1, 1 do", pool)
        for needle in ('table.insert(made.rings, { part = ring2, token = 0, tween = nil })', "table.insert(made.cracks, crack2)", "table.insert(made.weakSpots, { part = weak2, token = 0, tween = nil })", "table.insert(made.breakShades, { part = shade2, token = 0, tween = nil })"):
            self.assertIn(needle, pool)
        self.assertIn("local seamSlotIndex = setmetatable({}, { __mode = \"k\" })", c)
        self.assertIn("slotNow = (seamSlotCount - 1) % 2 + 1", c)
        for fname in ("local function impactRing", "local function impactCrack", "local function weakSpot", "local function breakShade"):
            blk = fn_next(c, fname)
            self.assertIn("seamStageCue.slot", blk, fname)
        self.assertIn("made.rings[((seamStageCue.slot or 1) - 1) % #made.rings + 1]", c)
        self.assertIn("made.cracks[((seamStageCue.slot or 1) - 1) % #made.cracks + 1]", c)
        self.assertIn("made.weakSpots[((seamStageCue.slot or 1) - 1) % #made.weakSpots + 1]", c)
        self.assertIn("made.breakShades[((seamStageCue.slot or 1) - 1) % #made.breakShades + 1]", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
