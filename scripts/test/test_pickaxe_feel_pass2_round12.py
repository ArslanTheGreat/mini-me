"""Pickaxe feel pass 2 round 12: slash sweeps with staggered fades and dimmer tail (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round12SlashSweep(unittest.TestCase):
    def test_staggered_fades_and_tail_alpha(self):
        j = code(JUICE)
        self.assertIn("slashStagger = 0.012,", j)
        self.assertIn("slashTailAlpha = 0.38,", j)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        self.assertIn("arc.Transparency = 0.08", sl)
        self.assertIn("local tailAlpha = math.clamp(finiteNumber(CONFIG.slashTailAlpha, 0.38), 0.08, 0.9)", sl)
        self.assertIn("arc.Transparency = math.min(1, arc.Transparency + (tailAlpha - arc.Transparency) * (1 - t))", sl)
        self.assertIn("local stagger = math.clamp(finiteNumber(CONFIG.slashStagger, 0.012), 0, 0.05)", sl)
        self.assertIn("local delay = (i - 1) * stagger", sl)
        self.assertIn("local function startFade()", sl)
        self.assertIn("if slot.token ~= token then", sl)
        self.assertIn("task.delay(delay, startFade)", sl)
        self.assertLess(sl.index("local delay = (i - 1) * stagger"), sl.index("startFade()"))
        self.assertGreater(0.38, 0.08)
if __name__ == "__main__":
    unittest.main()
