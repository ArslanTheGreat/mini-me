"""Pickaxe feel pass 7 round 14: hit streak lightens the impact flash (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round14StreakFlash(unittest.TestCase):
    def test_streak_flash_helper_and_impact_frame(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakFlash(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakFlash"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 - (s / 0.24) * 0.12, 0.88, 1.0)", fn)
        jc = code(JCLIENT)
        imp = jc[jc.index("local function impactFrameFlash"):jc.index("local function shake")]
        old = "impactFrame.BackgroundTransparency = 0.12 - Juice.hitStreakGlow(state.hitHeat) * 0.08"
        self.assertIn(old, imp)
        for s in ("local flash = Juice.hitStreakFlash(state.hitHeat)",
                  "impactFrame.BackgroundTransparency = math.clamp(impactFrame.BackgroundTransparency * flash, 0.02, 0.9)"):
            self.assertIn(s, imp)
        self.assertLess(imp.index(old), imp.index("local flash = Juice.hitStreakFlash(state.hitHeat)"))
        self.assertLess(imp.index("impactFrame.BackgroundTransparency = math.clamp"), imp.index("impactTint.Brightness = math.clamp(finiteNumber(CONFIG.impactFrameBrightness, 0.08), 0, 0.6)"))
if __name__ == "__main__":
    unittest.main()
