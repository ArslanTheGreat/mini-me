"""Source rules for the movement runner (pass 161).

The maths live in `Shared/MovePose` and are proved by `test_move_pose.py`. This file proves the wiring: one
runner per character, a quiet standing pose, a stop on death, respawn and leave, and no write on the right
shoulder, which `PickaxeIK` owns for the length of a swing.
"""
from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
POSE = SRC / "shared" / "MovePose.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


class RunnerWiringTest(unittest.TestCase):
    def test_the_runner_steps_and_applies_once_a_frame(self) -> None:
        source = text(RUNNER)
        self.assertIn("MovePose.step(runner.state", source, "the runner never steps the pose")
        self.assertIn("MovePose.apply(runner.joints, runner.state)", source, "the runner never writes the pose")
        self.assertIn("RunService.Heartbeat:Connect", source, "the runner has no frame loop")
        self.assertEqual(source.count("MovePose.apply("), 1, "the pose is written from more than one place")

    def test_standing_still_writes_nothing(self) -> None:
        source = text(RUNNER)
        self.assertIn("if speed < MovePoseRunner.QUIET_SPEED then", source, "a standing character is still written")
        block = source[source.index("if speed < MovePoseRunner.QUIET_SPEED"):]
        blocker = block.split("runner.written = MovePose.apply", 1)[0]
        self.assertIn("return 0", blocker, "the quiet branch does not return before the write")

    def test_the_right_shoulder_is_never_written(self) -> None:
        source = text(RUNNER)
        self.assertIn("joints.shoulderRight = nil", source, "the runner still takes the right shoulder")
        self.assertNotIn('jointOn("RightUpperArm"', source, "the runner binds the right shoulder itself")

    def test_it_stops_on_death_respawn_and_leave(self) -> None:
        source = text(RUNNER)
        self.assertIn("character.Died:Connect", source, "a dead rig keeps being written")
        self.assertIn("MovePoseRunner.detach(character)", source, "there is no detach path")
        self.assertIn("player.CharacterRemoving:Connect", source, "a leaving character is not detached")
        self.assertIn("Players.PlayerRemoving:Connect", source, "a leaving player is not detached")

    def test_it_publishes_the_numbers_it_used(self) -> None:
        source = text(RUNNER)
        for name in ("HG_PoseDirection", "HG_PoseYaw", "HG_PoseLean", "HG_PoseBank", "HG_PoseWaist",
                     "HG_PoseArmOpen", "HG_PoseStride", "HG_PoseSpeed"):
            self.assertIn(name, source, "the pose number %s is not published" % name)

    def test_the_module_keeps_no_new_asset_and_no_new_speed(self) -> None:
        pose = text(POSE)
        self.assertIn("MovePose.WALK_SPEED = 18", pose, "the walk speed moved")
        self.assertIn("MovePose.SPRINT_SPEED = 26", pose, "the sprint speed moved")
        runner = text(RUNNER)
        self.assertNotIn("LoadAnimation", runner, "the runner loads a clip of its own")
        self.assertNotIn("AnimationId", runner, "the runner uses an asset")


if __name__ == "__main__":
    unittest.main()
