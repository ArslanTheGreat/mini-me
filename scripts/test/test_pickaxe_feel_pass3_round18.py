"""Pickaxe feel pass 3 round 18: fast hits build shared streak heat (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round18Streak(unittest.TestCase):
    def test_streak_heat_shared_on_hit(self):
        j = code(JUICE)
        for key in ("hitStreakWindow = 0.9,", "hitStreakStep = 0.08,", "hitStreakMax = 0.24,"):
            self.assertIn(key, j)
        c = code(CLIENT)
        self.assertIn("local streakWindow = math.clamp(finiteNumber(CONFIG.hitStreakWindow, 0.9), 0.2, 3)", c)
        self.assertIn("if state.lastHitClock and (now - state.lastHitClock) <= streakWindow then", c)
        self.assertIn("state.hitStreak = math.min(2, (state.hitStreak or 0) + 1)", c)
        self.assertIn("state.hitHeat = math.min(finiteNumber(CONFIG.hitStreakMax, 0.24), (state.hitStreak or 0) * finiteNumber(CONFIG.hitStreakStep, 0.08))", c)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        sp = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        fn = c[c.index("local function impactFrameFlash"):c.index("local function shake")]
        for part in (sl, sp):
            self.assertIn("local streak = math.clamp(finiteNumber(state.hitHeat, 0), 0, 0.24)", part)
            self.assertIn("hotMix = math.clamp(hotMix + streak, 0, 0.95)", part)
        self.assertIn("local streak = math.clamp(finiteNumber(state.hitHeat, 0), 0, 0.24)", fn)
        self.assertIn("scale = math.clamp(scale * (1 + streak * 0.6), 0.75, 1.6)", fn)
        look = c[c.index("local function clearLook()"):c.index("local function pickNow()")]
        self.assertIn("state.hitHeat = 0", look)
        self.assertIn("state.hitStreak = 0", look)
        self.assertIn("state.lastHitClock = nil", look)
if __name__ == "__main__":
    unittest.main()
