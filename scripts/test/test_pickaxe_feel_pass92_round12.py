"""Pickaxe feel pass 92 round 12: hit pitch rises with seam stage as pass 88 set (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass92Round12Test(unittest.TestCase):
    def test_round_12_stage_pitch(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("local soundStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)", hs)
        self.assertIn("local soundStagePitch = 1 + soundStage * math.clamp(finiteNumber(CONFIG.soundStagePitch, 0.03), 0, 0.12)", hs)
        self.assertIn("soundPitch(Juice.pitch() * Juice.hitStreakPitch(state.hitHeat) * soundStagePitch * orePitch)", hs)
        def pitch(stage, ore=False):
            return 1.0 * (1 + max(0, min(3, stage)) * 0.03) * (0.92 if ore else 1.0)
        self.assertLess(pitch(0), pitch(1))
        self.assertLess(pitch(1), pitch(2))
        self.assertLess(pitch(2), pitch(3))
        self.assertLess(pitch(3, True), pitch(3))
        parity(self)
if __name__ == "__main__":
    unittest.main()
