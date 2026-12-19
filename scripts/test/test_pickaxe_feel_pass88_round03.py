"""Pickaxe feel pass 88 round 03: crack grows with the seam stage so a near-break seam reads stronger (TEST ONLY)."""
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
class PickaxeFeelPass88Round03Test(unittest.TestCase):
    def test_round_03_crack_stage(self):
        crack = fn(code(CLIENT), "local function impactCrack", "local function impactRing")
        self.assertIn("local seamStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)", crack)
        self.assertIn("impactCrackStageGain", crack)
        self.assertIn("length = length * (1 + seamStage * crackStageGain)", crack)
        self.assertIn("width = width * (1 + seamStage * crackStageGain * 0.5)", crack)
        self.assertLess(crack.index("impactCrackStageGain"), crack.index("if breakingHit then"))
        def crack_len(stage, gain=0.12):
            return 0.7 * (1 + stage * gain)
        self.assertGreater(crack_len(3), crack_len(2))
        self.assertGreater(crack_len(2), crack_len(1))
        self.assertGreater(crack_len(1), crack_len(0))
        parity(self)
if __name__ == "__main__":
    unittest.main()
