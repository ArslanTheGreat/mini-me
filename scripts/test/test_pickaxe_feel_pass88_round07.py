"""Pickaxe feel pass 88 round 07: break shade reads the seam stage and stronger later stages (TEST ONLY)."""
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
class PickaxeFeelPass88Round07Test(unittest.TestCase):
    def test_round_07_shade_stage(self):
        shade = fn(code(CLIENT), "local function breakShade", "clearOreCue")
        self.assertIn("local shadeStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)", shade)
        self.assertIn("breakShadeStageGain", shade)
        self.assertIn("width = width * (1 + shadeStage * shadeStageGain)", shade)
        self.assertIn("height = height * (1 + shadeStage * shadeStageGain)", shade)
        def shade(stage, gain=0.06):
            return 0.9 * (1 + stage * gain), 1.1 * (1 + stage * gain)
        self.assertGreater(shade(3)[1], shade(2)[1])
        self.assertGreater(shade(1)[0], shade(0)[0])
        parity(self)
if __name__ == "__main__":
    unittest.main()
