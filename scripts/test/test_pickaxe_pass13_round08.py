"""Pass 13 round 8: PickaxeCarry keeps the sling head up and back clear of the head."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round08Test(unittest.TestCase):
    def test_head_direction_clears_head_and_camera(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        basis = code[code.index("local function carryBasis(): CFrame"):code.index("function PickaxeCarry.carryHandleCFrame")]
        self.assertIn("local rawAxis = if headValid then rawHead.Unit else nil", basis)
        self.assertIn("local headClear = rawAxis ~= nil and rawAxis.Y > 0.1 and rawAxis.Z > -0.05", basis)
        self.assertIn("local headAxis = if headClear then rawAxis else Vector3.new(0.25, 0.86, 0.44).Unit", basis)
        self.assertLess(basis.index("local headClear"), basis.index("local headAxis ="))


if __name__ == "__main__":
    unittest.main()
