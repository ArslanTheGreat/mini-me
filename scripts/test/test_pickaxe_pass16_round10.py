"""Pass 16 round 10: PickaxeCarry protects third-person camera bounds while the shoulder carry renders."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round10Test(unittest.TestCase):
    def test_carry_protects_camera_bounds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        helper = code[code.index("local function protectCarryCamera()"):code.index("local function carryBasis(): CFrame")]
        step = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        self.assertIn("local p = Players.LocalPlayer", helper)
        self.assertIn("if p.CameraMode ~= Enum.CameraMode.Classic then", helper)
        self.assertIn("if type(p.CameraMinZoomDistance) ~= \"number\" or p.CameraMinZoomDistance ~= 8 then", helper)
        self.assertIn("if type(p.CameraMaxZoomDistance) ~= \"number\" or p.CameraMaxZoomDistance ~= 12 then", helper)
        call = "if weight > 0 then\n\t\tprotectCarryCamera()\n\tend"
        self.assertIn(call, step)
        self.assertLess(step.index("local weight = st.weight"), step.index(call))
        self.assertLess(step.index(call), step.index("if weight <= 0 then"))


if __name__ == "__main__":
    unittest.main()
