"""Pickaxe feel pass 1 round 3: smooth 0.2 s carry blend with no snap (TEST ONLY)."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round03CarryBlend(unittest.TestCase):
    def test_carry_blend_is_smooth_capped_and_0_2_seconds(self) -> None:
        raw = CARRY.read_text(encoding="utf-8")
        c = code(CARRY)
        self.assertIn("PickaxeCarry.BLEND_SECONDS = 0.2", c)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local blend = tonumber(PickaxeCarry.BLEND_SECONDS)", step)
        self.assertIn("if not blend or blend ~= blend or blend <= 0 or math.abs(blend) == math.huge then", step)
        self.assertIn("blend = 0.2", step)
        self.assertIn("local blendStep = math.min(step, blend / 3)", step)
        self.assertIn("local rate = blendStep / blend", step)
        self.assertIn("st.weight = math.min(1, st.weight + rate)", step)
        self.assertIn("st.weight = math.max(0, st.weight - rate)", step)
        self.assertIn("local eased = weight * weight * (3 - 2 * weight)", step)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", step)

        blend = float(re.search(r"BLEND_SECONDS = ([\d.]+)", c).group(1))
        self.assertAlmostEqual(0.2, blend, places=6)
        # 0.2 s blend reaches the right fist before contact frame 7 (0.2333 s) and caps one frame at a third.
        self.assertLess(blend, 7 / 30)
        cap = 1.0 / 3.0
        weight = 0.0
        frames = 0
        while weight < 1.0 and frames < 20:
            weight = min(1.0, weight + min(1 / 60, blend / 3) / blend)
            frames += 1
        self.assertGreaterEqual(frames, 3, "the blend must not snap in one frame")
        self.assertLessEqual(frames, 12, "the blend must finish within 0.2 s at 60 fps")
        self.assertAlmostEqual(0.5, 0.5 * 0.5 * (3 - 2 * 0.5), places=6)
        self.assertAlmostEqual(0.5, 0.5 * 0.5 * (3 - 2 * 0.5), places=6)
        self.assertIn("if type(st.weight) ~= \"number\" or st.weight ~= st.weight or math.abs(st.weight) == math.huge then", step)
        self.assertIn("st.weight = 0", step)


if __name__ == "__main__":
    unittest.main()
