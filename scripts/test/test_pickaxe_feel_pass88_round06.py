"""Pickaxe feel pass 88 round 06: weak spot follows the seam stage and keeps the hit count (TEST ONLY)."""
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
class PickaxeFeelPass88Round06Test(unittest.TestCase):
    def test_round_06_weak_stage(self):
        weak = fn(code(CLIENT), "local function weakSpot", "local function breakDust")
        self.assertIn("local count = (seamHits[seam] or 0) + 1", weak)
        self.assertIn("local seamStage = math.clamp(finiteNumber(seamStageNow(seam, breakingHit), 0), 0, 3)", weak)
        self.assertIn("if seamStage > count then", weak)
        self.assertIn("count = seamStage", weak)
        self.assertIn("seamHits[seam] = count", weak)
        self.assertLess(weak.index("seamStageNow(seam, breakingHit)"), weak.index("if count < needHits then"))
        # Model: first hit fresh chip, stage 2 weak spot, stage 3 strong grow.
        def grow(count, need=2, g=0.05):
            return 1 + min(max(count - need, 0), 4) * g
        self.assertEqual(grow(1), 1)
        self.assertGreater(grow(3), grow(2))
        self.assertGreaterEqual(grow(2), grow(1))
        parity(self)
if __name__ == "__main__":
    unittest.main()
