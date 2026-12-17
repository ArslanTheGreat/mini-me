"""Pass 15 round 1: PickaxeCarry.carryHandleCFrame keeps the sling offset inside a shoulder envelope."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round01Test(unittest.TestCase):
    def test_carry_offset_axis_envelope(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.carryHandleCFrame()"):code.index("function PickaxeCarry.isSwinging")]
        guard = "local offsetAxisValid = safeOffset.X >= -0.1 and safeOffset.X <= 1.2 and safeOffset.Y >= 0 and safeOffset.Y <= 1.6 and safeOffset.Z >= 0.1 and safeOffset.Z <= 1.4"
        self.assertIn("local offsetValid = ok and offset and isFiniteNumber(offsetMag) and offsetMag <= 3", fn)
        self.assertIn("local safeOffset = if offsetValid then offset else Vector3.new(0.35, 0.75, 0.65)", fn)
        self.assertIn(guard, fn)
        self.assertIn("if not offsetAxisValid then\n\t\tsafeOffset = Vector3.new(0.35, 0.75, 0.65)\n\tend", fn)
        self.assertLess(fn.index("local safeOffset = if offsetValid then offset else Vector3.new(0.35, 0.75, 0.65)"), fn.index(guard))
        self.assertLess(fn.index("if not offsetAxisValid then"), fn.index("return CFrame.new(safeOffset) * carryBasis()"))


if __name__ == "__main__":
    unittest.main()
