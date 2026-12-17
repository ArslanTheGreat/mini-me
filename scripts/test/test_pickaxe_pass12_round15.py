"""Pass 12 round 15: PickaxeCarry guards non-finite carry constants."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round15Test(unittest.TestCase):
    def test_carry_pose_constants_must_be_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        self.assertIn("local function finiteVector3(v): (boolean, Vector3?)", code)
        self.assertIn("if not isFiniteNumber(x) or not isFiniteNumber(y) or not isFiniteNumber(z) then", code)
        basis = code[code.index("local function carryBasis(): CFrame"):code.index("function PickaxeCarry.carryHandleCFrame")]
        self.assertIn("local okHead, rawHead = finiteVector3(PickaxeCarry.CARRY_HEAD_DIR)", basis)
        self.assertIn("else Vector3.new(0.25, 0.86, 0.44).Unit", basis)
        self.assertNotIn("local headAxis = PickaxeCarry.CARRY_HEAD_DIR", basis)
        pose = code[code.index("function PickaxeCarry.carryHandleCFrame(): CFrame"):code.index("function PickaxeCarry.isSwinging")]
        self.assertIn("local ok, offset = finiteVector3(PickaxeCarry.CARRY_OFFSET)", pose)
        self.assertIn("else Vector3.new(0.35, 0.75, 0.65)", pose)


if __name__ == "__main__":
    unittest.main()
