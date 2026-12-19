"""Pickaxe feel pass 4 round 15: hit streak raises the hit sound pitch (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round15StreakPitch(unittest.TestCase):
    def test_streak_pitch_helper_and_sound_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakPitch(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakPitch"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + s * 0.35, 1.0, 1.12)", fn)
        jc = code(JCLIENT)
        hs = jc[jc.index("local function hitSound()"):jc.index("local Seams = require")]
        self.assertIn("sound.PlaybackSpeed = soundPitch(Juice.pitch() * Juice.hitStreakPitch(state.hitHeat)", hs)
        self.assertAlmostEqual(1 + 0.24 * 0.35, 1.084, places=4)
if __name__ == "__main__":
    unittest.main()
