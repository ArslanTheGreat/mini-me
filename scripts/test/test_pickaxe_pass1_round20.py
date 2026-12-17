"""Pass 1 round 20: the clip waist pitch drives R6 RootJoint C0 and restores the base C0."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SWING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round20Test(unittest.TestCase):
    def test_root_pitch_is_written_on_root_joint_c0_and_restored(self) -> None:
        code = strip_comments(SWING.read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6"):code.index("function PickaxeSwing.play(")]
        self.assertIn("local rootJoint = r6JointOf(character, PickaxeClip.R6_ROOT)", play)
        self.assertIn('rootBaseC0 = if rootJoint and rootJoint:IsA("Motor6D") then rootJoint.C0 else nil', play)
        self.assertIn("rootPose = CFrame.identity", play)
        render = code[code.index("RunService:BindToRenderStep"):code.index("function PickaxeSwing.play(")]
        self.assertIn("local rootJoint = current.r6 and current.rootJoint", render)
        self.assertIn("local rootPivot = current.rootBaseC0.Position", render)
        self.assertIn("rootJoint.C0 = CFrame.new(rootPivot) * current.rootPose * CFrame.new(-rootPivot) * current.rootBaseC0", render)
        presim = code[code.index("RunService.PreSimulation:Connect"):code.index("function PickaxeSwing.stop(")]
        self.assertIn("state.rootPose = CFrame.Angles(math.rad(pose.rootPitch), math.rad(pose.twist or 0), 0)", presim)
        release = code[code.index("function PickaxeSwing.release(character)"):code.index("function PickaxeSwing.attach(tool, character)")]
        self.assertIn("if state.rootJoint and state.rootBaseC0 then", release)
        self.assertIn("state.rootJoint.C0 = state.rootBaseC0", release)
        self.assertNotIn(".Transform", code)


if __name__ == "__main__":
    unittest.main()
