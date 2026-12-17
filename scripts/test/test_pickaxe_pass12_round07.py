"""Pass 12 round 7: PickaxeCarry.resolve requires HGGrip Part0 to be Right Arm."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round07Test(unittest.TestCase):
    def test_resolve_requires_grip_part0_arm(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function resolve(st)"):code.index("function PickaxeCarry.step")]
        self.assertIn("if joint.Part0 ~= arm then", fn)
        self.assertIn("return nil", fn)
        self.assertLess(fn.index("if joint.Part0 ~= arm then"), fn.index("st.arm = arm"))


if __name__ == "__main__":
    unittest.main()
