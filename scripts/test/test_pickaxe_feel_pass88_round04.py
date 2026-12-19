"""Pickaxe feel pass 88 round 04: ring grows with the seam stage (TEST ONLY)."""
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
class PickaxeFeelPass88Round04Test(unittest.TestCase):
    def test_round_04_ring_stage(self):
        ring = fn(code(CLIENT), "local function impactRing", "local function weakSpot")
        self.assertIn("local seamStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)", ring)
        self.assertIn("impactRingStageGain", ring)
        self.assertIn("size = size * (1 + seamStage * ringStageGain)", ring)
        self.assertLess(ring.index("impactRingStageGain"), ring.index("if breakingHit then"))
        def ring_size(stage, gain=0.10):
            return 0.6 * (1 + stage * gain)
        self.assertGreater(ring_size(3), ring_size(0))
        self.assertEqual([round(ring_size(i), 3) for i in range(4)], sorted({round(ring_size(i), 3) for i in range(4)}))
        parity(self)
if __name__ == "__main__":
    unittest.main()
