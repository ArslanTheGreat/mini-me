"""Pickaxe feel pass 3 round 12: slash stage core heat uses a valid stage row (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round12SlashCore(unittest.TestCase):
    def test_stage_core_read_before_hot_mix(self):
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        hm = sl.index("local hotMix = math.clamp(finiteNumber(CONFIG.slashHotMix, 0.45)")
        self.assertLess(sl.index("local stage = 1"), hm)
        self.assertLess(sl.index("local feel = Juice.stageFeel(stage)"), hm)
        self.assertLess(sl.index("local swing = Juice.swingFeel(stage)"), hm)
        self.assertIn("local core = math.clamp(finiteNumber(swing and swing.core, 0.45), 0, 0.95)", sl)
        self.assertIn("hotMix = math.clamp(hotMix + (core - 0.45), 0, 0.95)", sl)
        self.assertLess(sl.index("local core = math.clamp(finiteNumber(swing and swing.core, 0.45), 0, 0.95)"), sl.index("arc.Color = safeColour:Lerp(hotColour"))
if __name__ == "__main__":
    unittest.main()
