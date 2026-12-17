"""Pickaxe feel pass 5 round 17: hit streak lifts hit sound volume (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round17StreakVolume(unittest.TestCase):
    def test_streak_volume_helper_and_sound_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakVolume(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakVolume"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.2, 1.0, 1.2)", fn)
        jc = code(JCLIENT)
        hs = jc[jc.index("local function hitSound()"):jc.index("local Seams = require")]
        self.assertIn("sound.Volume = CONFIG.soundVolume * Juice.hitStreakVolume(state.hitHeat)", hs)
if __name__ == "__main__":
    unittest.main()
