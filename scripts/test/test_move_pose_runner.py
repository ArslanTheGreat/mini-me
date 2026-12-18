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
    def test_the_runner_steps_and_publishes_without_joint_writes(self) -> None:
        source = text(RUNNER)
        self.assertIn("MovePose.step(runner.state", source, "the runner never steps the pose")
        self.assertIn("RunService.Heartbeat:Connect", source, "the runner has no frame loop")
        self.assertIn("MovePoseRunner.easeFov(runner.character, runner.state, dt)", source)
        self.assertIn("publish(runner.character, runner.state)", source)
        for gone in ("MovePoseRunner.writeClip", "MovePoseRunner.writeUpgrade", "MovePoseRunner.prepareUpgrade",
                     "MovePoseRunner.stopTracks", "MovePoseRunner.releaseJoints", "MovePose.apply",
                     "MovePose.bind", ".C0 =", ".Transform ="):
            self.assertNotIn(gone, source, "the runner still writes a limb joint: " + gone)

    def test_standing_still_writes_the_idle(self) -> None:
        source = text(RUNNER)
        # PASS 195: standing still is a state we write, not a state we leave to a clip.
        self.assertIn('elseif speed < MovePoseRunner.QUIET_SPEED then "idle"', source,
                      "a standing character does not pick the idle state")
        self.assertNotIn("MovePoseRunner.restoreAnimator(runner.character)", source,
                         "the Animator is brought back for the player")
        self.assertIn("local leanTarget = if state.trueSpeed > 0.6 then MovePose.leanFor(state.trueSpeed) else 0",
                      text(POSE), "the shared pose keeps a non-zero lean target while moving")
        self.assertIn("MovePoseRunner.QUIET_SPEED = 0.6", source)

    def test_no_limb_joint_is_written_and_animate_is_left_alone(self) -> None:
        source = text(RUNNER)
        for gone in ("joint.C0", ".C0 =", ".Transform =", "joints.shoulderRight", "MovePoseRunner.JOINTS"):
            self.assertNotIn(gone, source, "the runner still touches a limb joint: " + gone)
        self.assertIn("local _animate = character:FindFirstChild(\"Animate\") -- left alone on purpose", source)
        self.assertIn("turnAlign.RigidityEnabled = true", source)

    def test_it_stops_on_death_respawn_and_leave(self) -> None:
        source = text(RUNNER)
        self.assertIn("watch(humanoid.Died", source, "a dead rig keeps being written")
        self.assertIn("MovePoseRunner.detach(character)", source, "there is no detach path")
        self.assertIn("player.CharacterRemoving:Connect", source, "a leaving character is not detached")
        self.assertIn("Players.PlayerRemoving:Connect", source, "a leaving player is not detached")

    def test_it_publishes_the_numbers_it_used(self) -> None:
        source = text(RUNNER)
        for name in ("HG_PoseDirection", "HG_PoseYaw", "HG_PoseLean", "HG_PoseBank", "HG_PoseWaist",
                     "HG_PoseArmOpen", "HG_PoseStride", "HG_PoseSpeed"):
            self.assertIn(name, source, "the pose number %s is not published" % name)

    def test_the_runner_is_the_one_clip_owner_and_keeps_the_speed(self) -> None:
        pose = text(POSE)
        self.assertIn("MovePose.WALK_SPEED = 18", pose, "the walk speed moved")
        self.assertIn("MovePose.SPRINT_SPEED = 26", pose, "the sprint speed moved")
        runner = text(RUNNER)
        self.assertEqual(1, runner.count("animator:LoadAnimation(animation)"),
                         "the runner loads a clip anywhere but the one owner function")
        # pass 27 round 7: one read rejects an unknown clip state before caching and one reads the asset id
        self.assertEqual(2, runner.count('LocomotionSet.IDS[state]'),
                         "the runner should read the asset id only in the state guard and the load")
        # Movement pass 27 round 07 (c76fb5cd): trackFor rejects a non-string or unknown state with
        # LocomotionSet.IDS[state] before the single clip-id assignment.
        self.assertEqual(1, runner.count('not LocomotionSet.IDS[state] then return nil end'),
                         "the runner has no trackFor clip-state guard")
        self.assertEqual(1, runner.count('animation.AnimationId = "rbxassetid://" .. tostring(LocomotionSet.IDS[state])'),
                         "the runner uses an asset id in more than one place")
        locomotion = text(SRC / "client" / "Locomotion.luau")
        self.assertNotIn("LoadAnimation", locomotion, "a second script loads a locomotion clip")


class BindAndDeathTest(unittest.TestCase):
    """The fault that hid the runner last pass: a Model has no `Died`, and the throw killed attach."""

    def test_death_is_the_humanoids_signal(self) -> None:
        source = text(RUNNER)
        self.assertNotIn("character.Died", source, "the runner connects to a Model's Died, which does not exist")
        self.assertIn("watch(humanoid.Died", source, "the death signal is not the Humanoid's")

    def test_every_connection_is_kept_and_dropped(self) -> None:
        source = text(RUNNER)
        self.assertIn("connections = {}", source, "the runner keeps no list of its connections")
        self.assertIn("table.insert(runner.connections", source, "a connection is made and not kept")
        self.assertIn("connection:Disconnect()", source, "detach does not disconnect what it connected")

    def test_it_refuses_loudly_and_gets_no_runner(self) -> None:
        source = text(RUNNER)
        self.assertIn("local function refuse(character, reason)", source, "a missing part returns silently")
        self.assertIn("warn(string.format(\"[Move] no runner for %s: %s\"", source, "the refusal is not printed")
        self.assertNotIn("MovePoseRunner.REQUIRED", source, "the runner must not require limb joints any more")
        for reason in ("no Humanoid", "no HumanoidRootPart"):
            self.assertIn(reason, source, "the refusal for %r is missing" % reason)

    def test_a_second_attach_binds_nothing_twice(self) -> None:
        source = text(RUNNER)
        block = source[source.index("function MovePoseRunner.attach"):source.index("local runner = {")]
        self.assertIn("if runners[character] then", block, "attach has no guard against a second bind")
        self.assertIn("return runners[character]", block, "a second attach makes a second runner")

    def test_the_self_test_covers_the_four_cases(self) -> None:
        path = ROOT / "scripts" / "test" / "move_pose_runner_selftest.luau"
        self.assertTrue(path.exists(), "the runner self-test file is gone")
        body = path.read_text(encoding="utf-8")
        for case in ('check("withHumanoid"', 'check("noHumanoid"', 'check("death"', 'check("respawn"'):
            self.assertIn(case, body, "the self-test has no %s case" % case)
        self.assertIn("MovePoseRunner.attach(char)", body, "the self-test never attaches a fake character")


if __name__ == "__main__":
    unittest.main()
