"""Pass 12 round 13: PickaxeCarry.step handles an invalid BLEND_SECONDS."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round13Test(unittest.TestCase):
    def test_step_guards_invalid_blend_seconds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        self.assertIn("local blend = tonumber(PickaxeCarry.BLEND_SECONDS)", fn)
        self.assertIn("if not blend or blend ~= blend or blend <= 0 or blend == math.huge then", fn)
        self.assertIn("blend = 0.2", fn)
        self.assertIn("local rate = dt and", fn)
        self.assertLess(fn.index("local blend = tonumber(PickaxeCarry.BLEND_SECONDS)"), fn.index("local rate = dt and"))


if __name__ == "__main__":
    unittest.main()
