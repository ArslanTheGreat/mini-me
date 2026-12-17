"""Pickaxe feel pass 8 round 15: hit streak raises the spark wave (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round15StreakWave(unittest.TestCase):
    def test_streak_wave_helper_and_spark_wave(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakWave(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakWave"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.3, 1.0, 1.3)", fn)
        jc = code(JCLIENT)
        sp = jc[jc.index("local function sparks"):jc.index("local function impactFrameFlash")]
        old = "local waveAmp = math.clamp(finiteNumber(CONFIG.sparkWave, 0.10), 0, 0.35)"
        new = "waveAmp = math.clamp(waveAmp * Juice.hitStreakWave(streak), 0, 0.45)"
        self.assertIn(old, sp)
        self.assertIn(new, sp)
        self.assertLess(sp.index(old), sp.index(new))
        self.assertLess(sp.index(new), sp.index("local sizeJitter = math.clamp(finiteNumber(CONFIG.sparkSizeJitter, 0.35), 0, 0.8)"))
if __name__ == "__main__":
    unittest.main()
