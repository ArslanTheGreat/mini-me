"""Pickaxe feel pass 4 round 8: return to shoulder has its own stage rhythm (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round08ReturnRhythm(unittest.TestCase):
    def test_return_rhythm_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RHYTHM_RETURN = { 1.0, 0.94, 1.06 }", c)
        fn = c[c.index("function PickaxeCarry.returnRhythmFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.RHYTHM_RETURN[n]", fn)
        self.assertIn("return math.clamp(value, 0.85, 1.25)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local rhythmReturn = PickaxeCarry.returnRhythmFor(rawStage)", step)
        self.assertIn("st.weight = math.max(0, st.weight - rate * (1 - soften) * rhythmReturn)", step)
        rows = [1.0, 0.94, 1.06]
        self.assertLess(rows[1], rows[0])
        self.assertGreater(rows[2], rows[0])
if __name__ == "__main__":
    unittest.main()
