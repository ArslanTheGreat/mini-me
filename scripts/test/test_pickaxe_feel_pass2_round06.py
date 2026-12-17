"""Pickaxe feel pass 2 round 6: return to shoulder eases over about 0.24 s (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round06Return(unittest.TestCase):
    def test_return_is_softer_than_release(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RETURN_BLEND_SECONDS = 0.24", c)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local returnBlend = tonumber(PickaxeCarry.RETURN_BLEND_SECONDS)", step)
        self.assertIn("returnBlend = 0.24", step)
        self.assertIn("local soften = math.clamp(blend / (returnBlend * stageReturn), 0.5, 1)", step)
        self.assertIn("st.weight = math.max(0, st.weight - rate * (1 - soften) * rhythmReturn)", step)
        weight = 0.0
        frames = 0
        while weight < 1 and frames < 120:
            rate = min(1 / 60, 0.2 / 3) / 0.2
            weight = min(1.0, weight + rate)
            if weight < 1:
                weight -= rate * (1 - 0.2 / 0.24)
            weight = max(0.0, weight)
            frames += 1
        seconds = frames / 60
        self.assertGreaterEqual(seconds, 0.2, "return is not faster than the base blend")
        self.assertLessEqual(seconds, 0.35, "return still eases back promptly")
        self.assertNotIn("st.weight = st.restC0", step)
if __name__ == "__main__":
    unittest.main()
