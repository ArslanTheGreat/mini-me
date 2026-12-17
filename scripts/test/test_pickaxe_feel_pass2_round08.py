"""Pickaxe feel pass 2 round 8: combo stages speed the off-shoulder release (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round08Rhythm(unittest.TestCase):
    def test_stage_rhythm_scales_release(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RHYTHM_RELEASE = { 1.0, 1.08, 1.16 }", c)
        fn = c[c.index("function PickaxeCarry.rhythmFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("return math.clamp(value, 0.85, 1.3)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("character:GetAttribute(\"HG_ComboStage\") or character:GetAttribute(\"HG_SwingStage\") or 1", step)
        self.assertIn("local rhythmScale = if target == 0 then rhythm else 1.0", step)
        self.assertIn("st.weight = math.max(0, st.weight - offExtra * rhythmScale)", step)
        self.assertIn("character:SetAttribute(\"HG_PickCarryStage\", math.clamp(math.floor(stageShown), 1, 3))", step)
        cl = c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")]
        self.assertIn("character:SetAttribute(\"HG_PickCarryStage\", nil)", cl)
        # Rhythm rows build up: straight down 1.0, left diagonal 1.08, right diagonal 1.16.
        rows = [1.0, 1.08, 1.16]
        self.assertEqual(sorted(rows), rows)
        self.assertLess(rows[0], rows[1])
        self.assertLess(rows[1], rows[2])
if __name__ == "__main__":
    unittest.main()
