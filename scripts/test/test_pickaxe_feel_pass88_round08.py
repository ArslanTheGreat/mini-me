"""Pickaxe feel pass 88 round 08: hit sound follows the seam stage and ore warms, one hit sound call (TEST ONLY)."""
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
class PickaxeFeelPass88Round08Test(unittest.TestCase):
    def test_round_08_sound_stage(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("local soundStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)", hs)
        self.assertIn("soundStagePitch", hs)
        self.assertIn("orePitch", hs)
        self.assertIn("state.impactOreHit == true", hs)
        self.assertIn("Juice.pitch() * Juice.hitStreakPitch(state.hitHeat) * soundStagePitch * orePitch", hs)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertEqual(imp.count("hitSound()"), 1)
        def pitch(stage, ore=False):
            return 1.0 * (1 + stage * 0.03) * (0.92 if ore else 1)
        self.assertGreater(pitch(3), pitch(1))
        self.assertLess(pitch(0, True), pitch(0, False))
        parity(self)
if __name__ == "__main__":
    unittest.main()
