"""Pass 15 round 2: PickaxeCarry.carryBasis keeps the sling head up and back inside a tighter envelope."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round02Test(unittest.TestCase):
    def test_carry_head_envelope(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function carryBasis(): CFrame"):code.index("function PickaxeCarry.carryHandleCFrame()")]
        guard = "local headEnvelope = headAxis.Y >= 0.55 and headAxis.Z >= 0.15 and math.abs(headAxis.X) <= 0.55"
        self.assertIn("local headClear = rawAxis ~= nil and rawAxis.Y > 0.1 and rawAxis.Z > -0.05", fn)
        self.assertIn("local headAxis = if headClear then rawAxis else Vector3.new(0.25, 0.86, 0.44).Unit", fn)
        self.assertIn(guard, fn)
        self.assertIn("if not headEnvelope then\n\t\theadAxis = Vector3.new(0.25, 0.86, 0.44).Unit\n\tend", fn)
        self.assertLess(fn.index("local headAxis = if headClear then rawAxis else Vector3.new(0.25, 0.86, 0.44).Unit"), fn.index(guard))
        self.assertLess(fn.index("if not headEnvelope then"), fn.index("local buttAxis = -headAxis"))


if __name__ == "__main__":
    unittest.main()
