"""Pass 16 round 9: PickaxeCarry.carryHandleCFrame shifts the sling clear of a hat or hair accessory."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round09Test(unittest.TestCase):
    def test_carry_head_accessory_clearance(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        helper = code[code.index("local function hasHeadAccessory(character): boolean"):code.index("local function carryBasis(): CFrame")]
        pose = code[code.index("function PickaxeCarry.carryHandleCFrame(): CFrame"):code.index("function PickaxeCarry.isSwinging")]
        step = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        self.assertIn("child:IsA(\"Accessory\")", helper)
        self.assertIn("Enum.AccessoryType.Hat", helper)
        self.assertIn("Enum.AccessoryType.Hair", helper)
        clearance = "if hasHeadAccessory(carryCharacter) then"
        self.assertIn(clearance, pose)
        self.assertIn("safeOffset = Vector3.new(safeOffset.X, math.min(safeOffset.Y + 0.05, 1.6), math.min(safeOffset.Z + 0.12, 1.4))", pose)
        self.assertLess(pose.index("local offsetAxisValid"), pose.index(clearance))
        self.assertLess(pose.index(clearance), pose.index("return CFrame.new(safeOffset) * carryBasis()"))
        self.assertIn("\tcarryCharacter = character\n\tlocal carryC0 =", step)
        self.assertIn("local carryC0 = st.arm.CFrame:Inverse() * st.torso.CFrame * PickaxeCarry.carryHandleCFrame() * joint.C1\n\tcarryCharacter = nil\n", step)


if __name__ == "__main__":
    unittest.main()
