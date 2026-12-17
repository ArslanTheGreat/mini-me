"""Pickaxe feel pass 3 round 17: impact frame and bar share the hit palette (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round17ImpactPalette(unittest.TestCase):
    def test_impact_uses_hit_hot_and_bar_warm(self):
        c = code(CLIENT)
        fn = c[c.index("local function impactFrameFlash"):c.index("local function shake")]
        self.assertIn("local hot = Juice.hitHot(stage)", fn)
        self.assertIn("local warm = math.clamp((scale - 1) * 1.6 + finiteNumber(swing and swing.barWarm, 0) + Juice.hitStreakWarm(state.hitHeat), 0, 0.55)", fn)
        self.assertIn("impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228):Lerp(hot, warm)", fn)
        self.assertIn("local barColour = if typeof(CONFIG.impactBarColour) == \"Color3\" then CONFIG.impactBarColour else Color3.fromRGB(255, 238, 196)", fn)
        self.assertIn("impactBar.BackgroundColor3 = barColour:Lerp(hot, Juice.hitStreakTint(state.hitHeat))", fn)
        look = c[c.index("local function clearLook()"):c.index("local function pickNow()")]
        self.assertIn("impactBar.BackgroundColor3 = Color3.fromRGB(255, 238, 196)", look)
        self.assertGreaterEqual(fn.count("impactBar.BackgroundColor3 = Color3.fromRGB(255, 238, 196)"), 1)
if __name__ == "__main__":
    unittest.main()
