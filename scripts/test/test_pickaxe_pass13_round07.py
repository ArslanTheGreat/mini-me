"""Pass 13 round 7: PickaxeCarry caps the sling offset magnitude."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round07Test(unittest.TestCase):
    def test_sling_offset_must_be_bounded(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        pose = code[code.index("function PickaxeCarry.carryHandleCFrame(): CFrame"):code.index("function PickaxeCarry.isSwinging")]
        self.assertIn("local offsetMag = if offset then offset.Magnitude else 0", pose)
        self.assertIn("local offsetValid = ok and offset and isFiniteNumber(offsetMag) and offsetMag <= 3", pose)
        self.assertIn("local safeOffset = if offsetValid then offset else Vector3.new(0.35, 0.75, 0.65)", pose)
        self.assertLess(pose.index("local offsetValid"), pose.index("local safeOffset"))


if __name__ == "__main__":
    unittest.main()
