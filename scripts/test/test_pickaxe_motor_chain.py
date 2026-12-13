"""The motor chain is the only thing that moves this rig's arm (pass 159)."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared"


class PickaxeMotorChainTest(unittest.TestCase):
    def setUp(self) -> None:
        self.chain = (SRC / "PickaxeMotorChain.luau").read_text(encoding="utf-8")
        self.swing = (SRC / "PickaxeSwing.luau").read_text(encoding="utf-8")
        self.clip = (SRC / "PickaxeClip.luau").read_text(encoding="utf-8")

    def test_it_drives_the_three_joints_the_swing_needs(self) -> None:
        for joint in ("RightShoulder", "RightElbow", "Waist"):
            self.assertIn(f'joint = "{joint}"', self.chain)

    def test_the_constraints_keep_the_walk(self) -> None:
        # the chain switches them off for the swing and back to the state it found
        self.assertIn("constraint.Enabled = false", self.chain)
        self.assertIn("constraint.Enabled = chain.wasEnabled[jointName] ~= false", self.chain)
        # and it never touches the locomotion set (comments aside)
        code = "\n".join(line for line in self.chain.splitlines() if not line.strip().startswith("--"))
        self.assertNotIn("LocomotionSet", code)

    def test_no_orphan_motors(self) -> None:
        # attach clears first, finish always ends in clear, and the old motor is destroyed by name
        self.assertIn("PickaxeMotorChain.clear(character)\n\tlocal chain", self.chain)
        self.assertIn("if chains[character] == chain then", self.chain)
        self.assertIn("PickaxeMotorChain.finish(character)", self.swing)
        self.assertIn('motor:Destroy()', self.chain)
        # a death, a respawn or a leaving character takes the motors with it
        self.assertIn("humanoid.Died:Connect(function()", self.swing)
        self.assertIn("Players.PlayerRemoving:Connect(function(leaving)", self.swing)
        self.assertIn("player.CharacterRemoving:Connect(function()", self.swing)
        self.assertIn("PickaxeMotorChain.clear(character)\n\tPickaxeIK.clear(character)\nend", self.swing)

    def test_a_chain_cannot_outlive_its_clip(self) -> None:
        self.assertIn("state.chain.startedAt > PickaxeClip.LENGTH + 0.4", self.swing)

    def test_the_hand_over_blends_and_does_not_snap(self) -> None:
        self.assertIn("motor.Transform = chain.base[jointName]:Lerp(target, k)", self.chain)
        self.assertIn("PickaxeMotorChain.BLEND_TIME = 2 / 30", self.chain)
        # the first and last key are the neutral on every joint, so the arm starts and ends where it stood
        self.assertIn("{ frame = 0, RightShoulder = 0, RightShoulderRoll = 0, RightElbow = 0, Waist = 0 }", self.clip)
        self.assertIn("{ frame = 20, RightShoulder = 0, RightShoulderRoll = 0, RightElbow = 0, Waist = 0 }", self.clip)

    def test_the_swing_loop_allocates_no_table_per_frame(self) -> None:
        self.assertIn("PickaxeClip.sampleInto(state.elapsed, state.pose or {})", self.swing)
        self.assertIn("function PickaxeClip.sampleInto(time: number, out)", self.clip)
        # the only per-frame work is the three motor writes
        self.assertIn("for jointName, motor in pairs(chain.motors) do", self.chain)

    def test_the_chain_is_off_until_a_build_moves_the_arm(self) -> None:
        # pass 159: the motors do not move this rig, so the swing must not disable the arm's constraints
        self.assertIn("PickaxeMotorChain.ENABLED = false", self.chain)
        self.assertIn("state.chain = if PickaxeMotorChain.ENABLED then PickaxeMotorChain.attach(character) else nil", self.swing)

    def test_the_contact_and_the_length_are_unchanged(self) -> None:
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", self.clip)
        self.assertIn("PickaxeClip.CONTACT_TIME = 7 / 30", self.clip)
        self.assertIn("PickaxeClip.LENGTH_FRAMES = 20", self.clip)
        self.assertIn("PickaxeClip.LENGTH = 20 / 30", self.clip)

    def test_the_keys_are_the_measured_ones(self) -> None:
        self.assertIn("{ frame = 4, RightShoulder = 60, RightShoulderRoll = 0, RightElbow = -45, Waist = 0 }", self.clip)
        self.assertIn("{ frame = 7, RightShoulder = -30, RightShoulderRoll = -40, RightElbow = -45, Waist = 30 }", self.clip)
        self.assertIn("{ frame = 12, RightShoulder = -30, RightShoulderRoll = 0, RightElbow = -90, Waist = 30 }", self.clip)


if __name__ == "__main__":
    unittest.main()
