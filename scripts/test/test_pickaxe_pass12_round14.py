"""Pass 12 round 14: PickaxeCarry.step caps the blend step on a long frame."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round14Test(unittest.TestCase):
    def test_step_caps_blend_step_on_long_frame(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        self.assertIn("local blendStep = math.min(step, blend / 3)", fn)
        self.assertIn("local rate = dt and (blendStep / blend) or 0", fn)
        self.assertNotIn("dt and (step / blend)", fn)
        self.assertLess(fn.index("local blendStep = math.min(step, blend / 3)"), fn.index("local rate = dt and"))


if __name__ == "__main__":
    unittest.main()
