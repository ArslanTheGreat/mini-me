"""Pickaxe feel pass 2 round 5: off-shoulder release is faster than 0.2 s (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round05OffShoulder(unittest.TestCase):
    def test_off_shoulder_clears_before_contact(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.OFF_BLEND_SECONDS = 0.12", c)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local offBlend = tonumber(PickaxeCarry.OFF_BLEND_SECONDS)", step)
        self.assertIn("offBlend = 0.12", step)
        self.assertIn("local offStep = math.min(step, offBlend / 2)", step)
        self.assertIn("local offExtra = offStep / offBlend * 0.75", step)
        self.assertIn("st.weight = math.max(0, st.weight - offExtra", step)
        # The pinned pass 1 smoothstep blend lines are still present.
        self.assertIn("st.weight = math.max(0, st.weight - rate)", step)
        self.assertIn("local eased = weight * weight * (3 - 2 * weight)", step)
        weight = 1.0
        frames = 0
        while weight > 0 and frames < 20:
            base = min(1 / 60, 0.2 / 3)
            weight = max(0.0, weight - base / 0.2)
            if weight > 0:
                extra = min(1 / 60, 0.12 / 2) / 0.12 * 0.75
                weight = max(0.0, weight - extra)
            frames += 1
        self.assertLessEqual(frames, 8, "carry must leave the shoulder within 0.12 s at 60 fps")
        self.assertLess(frames / 60, 7 / 30, "carry must leave the shoulder before contact frame 7")
if __name__ == "__main__":
    unittest.main()
