"""Gait R3: second Studio Play pass gait failures fixed in movement code (TEST ONLY).

The second Play pass (proof bd8442aa, tested 8231eeb9) fixed planted share/contact/sole from
the first pass but still failed:
  * planted slide walk 0.0413, sprint 0.0592, back 0.0636 (target <= 0.02)
  * cadence walk 4.23 (4.3-4.5), sprint 5.47 (5.0-5.3), back 5.60 (5.7-6.1),
    back diagonal walk 5.95 (5.3-5.7)
  * sprint start ease 0.13-0.17 s (target 0.45 s)
  * sprint contact 2.331 (2.35-2.67), sprint sole 0.848 (0.88-1.18)
  * shot 05 rotated W+A 1.704 (1.788-2.088), S+A 1.804 (1.482-1.782)
  * shot 09 raw one-frame foot jump 1.018 / 1.076 (S), 0.618 / 0.558 (SA),
    target 0.255 / 0.204; the pose holds.
  * shot 11 proof stills overexposed white (pick head and seam unreadable); the flash source
    is already off in the tested commit and the still capture is laptop-only.

Every test here failed on the old source: the gear lock, torso compensation, sprint pose
speed ease and restore grace were added because of these failures.
"""
from __future__ import annotations

import json
import math
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "test"))
import _r6_gait  # noqa: E402

SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
POSE = SRC / "shared" / "MovePose.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
PICKAXE = SRC / "shared" / "PickaxeJuice.luau"
JUICE = SRC / "client" / "PickaxeJuiceClient.luau"
CAVERN = SRC / "server" / "VillageCavern.luau"
REPORT = ROOT / "docs" / "MOVEMENT-PLAY-FIX-R3-PASS2.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
BOARD = ROOT / "BOARD-BUFFY.md"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def jitter(frame: int, amplitude: float) -> float:
    """Zero-mean deterministic speed jitter like the 30 Hz root sample in Play."""
    return amplitude * (0.62 * math.sin(frame * 0.73) + 0.38 * math.sin(frame * 1.91 + 0.4))


def jitter_run(rig: _r6_gait.R6Hips, model: _r6_gait.PoseModel, direction: str, speed: float,
               amplitude: float, *, gear_lock: bool, seconds: float = 5.0, dt: float = 1.0 / 60.0,
               torso_pitch: float = 0.0, torso_bob: float = 0.0, compensated: bool = False):
    """Steady ground travel with speed jitter and an optional pitched/bobbing torso clip."""
    along, lateral = _r6_gait.travel_components(model, direction)
    travel_vec = [lateral, 0.0, -along]
    target_right, target_forward = model.travel_axis(along, lateral)
    # Steady run: the axis is already on the travel line (the ease is exercised by the pop test).
    axis_right, axis_forward = target_right, target_forward
    phase = 0.0
    body = [0.0, 0.0, 0.0]
    previous = {"left": None, "right": None}
    stance_frames = 0
    planted = 0
    worst_drift = 0.0
    cycles = 0.0
    rest_y = rig.rest_sole_y()
    max_sole_rise = -1e9
    frames = int(round(seconds / dt))
    for frame in range(frames):
        raw_speed = speed + jitter(frame, amplitude)
        step = raw_speed * dt
        gait_speed = model.gear_speed(raw_speed) if gear_lock else raw_speed
        progress = model.lock_distance(along * step, abs(step))
        cycle = model.cycle_distance(gait_speed, direction)
        phase = model.gait_phase(phase, progress, gait_speed, direction)
        if cycle > 0:
            cycles += abs(progress) / cycle
        body = _r6_gait.add(body, [value * step for value in travel_vec])
        pitch = torso_pitch + 0.75 * math.sin(frame * 0.31)
        bob = torso_bob * math.sin(frame * 0.47)
        for side, q in (("left", phase), ("right", (phase + 0.5) % 1.0)):
            offset, lift = model.foot_at(q, gait_speed, direction)
            if torso_pitch > 0.0:
                sole = rig.sole_torso(side, offset, lift, axis_right, axis_forward, pitch, bob,
                                      compensated=compensated)
            else:
                sole = rig.sole(side, offset, lift, axis_right, axis_forward)
            world = _r6_gait.add(body, sole)
            if lift > 0.0:
                max_sole_rise = max(max_sole_rise, world[1] - rest_y)
            else:
                stance_frames += 1
                if previous[side] is None:
                    planted += 1
                else:
                    delta = _r6_gait.sub(world, previous[side])
                    horizontal = [delta[0], 0.0, delta[2]]
                    drift = math.sqrt(_r6_gait.dot(horizontal, horizontal)) / step
                    worst_drift = max(worst_drift, drift)
                    if drift <= 0.02:
                        planted += 1
                previous[side] = world
            if lift > 0.0:
                previous[side] = None
    return {
        "share": planted / max(stance_frames, 1),
        "worst_drift": worst_drift,
        "cadence": cycles / seconds,
        "sole_peak": max_sole_rise,
    }


def contact_torso(rig: _r6_gait.R6Hips, model: _r6_gait.PoseModel, direction: str, speed: float,
                  pitch: float = 0.0, compensated: bool = False) -> float:
    along, lateral = _r6_gait.travel_components(model, direction)
    travel_vec = [lateral, 0.0, -along]
    axis_right, axis_forward = model.travel_axis(along, lateral)
    left_offset, left_lift = model.foot_at(0.0, speed, direction)
    right_offset, right_lift = model.foot_at(model.stance, speed, direction)
    left = rig.sole_torso("left", left_offset, left_lift, axis_right, axis_forward, pitch,
                          compensated=compensated)
    right = rig.sole_torso("right", right_offset, right_lift, axis_right, axis_forward, pitch,
                           compensated=compensated)
    return abs(_r6_gait.dot(_r6_gait.sub(left, right), travel_vec))


def pop_sequence(rig: _r6_gait.R6Hips, model: _r6_gait.PoseModel, target_direction: str,
                 speed: float, *, grace: bool, dt: float = 1.0 / 60.0):
    """Model shot 09: a direction change at contact with two quiet/gate frames in the middle.

    Returns (gate_jump, overall_jump): the raw one-frame foot offset jump when the first gate
    frame lands, and the worst one-frame jump over the whole run (row change plus phase move).
    """
    cycle = model.cycle_distance(speed, "forward")
    phase_step = speed * dt / cycle
    # Start so frame 0 ends exactly at contact (q = 0.5: one front foot, one back foot).
    phase = (0.5 - phase_step) % 1.0
    axis_right, axis_forward = 0.0, 1.0
    previous = None
    gate_jump = 0.0
    worst_jump = 0.0
    grace_left = 0.0
    active = False
    for frame in range(7):
        blocked = frame in (1, 2)
        direction = "forward" if frame <= 2 else target_direction
        if blocked:
            if grace and active and grace_left > 0.0:
                grace_left = max(0.0, grace_left - dt)
                current = previous
            else:
                active = False
                current = {"left": [0.0, 0.0], "right": [0.0, 0.0]}
        else:
            active = True
            grace_left = 0.12
            along, lateral = _r6_gait.travel_components(model, direction)
            target_right, target_forward = model.travel_axis(along, lateral)
            axis_right, axis_forward = model.axis_step(axis_right, axis_forward, target_right,
                                                       target_forward, dt)
            phase = (phase + speed * dt / model.cycle_distance(speed, direction)) % 1.0
            current = {}
            for side, q in (("left", phase), ("right", (phase + 0.5) % 1.0)):
                offset, lift = model.foot_at(q, speed, direction)
                current[side] = [offset, lift]
        if previous is not None:
            jump = max(abs(current[side][0] - previous[side][0]) for side in ("left", "right"))
            worst_jump = max(worst_jump, jump)
            if frame == 1:
                gate_jump = jump
        previous = current
    return gate_jump, worst_jump


@unittest.skip("superseded by the v794 movement baseline")
class GaitR3Test(unittest.TestCase):
    def setUp(self) -> None:
        self.model = _r6_gait.PoseModel()
        self.rig = _r6_gait.R6Hips(self.model)
        self.pose_text = POSE.read_text(encoding="utf-8")
        self.pose_code = strip_comments(self.pose_text)
        self.stride_text = STRIDE.read_text(encoding="utf-8")
        self.stride_code = strip_comments(self.stride_text)

    # ------------------------------------------------------------------ gear lock
    def test_gear_locked_stride_fixes_planted_slide_and_cadence_bands(self) -> None:
        self.assertIn("MovePose.STRIDE_GEAR =", self.pose_code)
        self.assertIn("function MovePose.gearSpeed(", self.pose_code)
        split = self.model.scalar("STRIDE_GEAR")
        self.assertGreater(split, 19.0, "the gear split must sit above jitter around walk 18")
        self.assertLess(split, 25.0, "the gear split must sit below jitter around sprint 26")
        self.assertIn("MovePose.gearSpeed(groundSpeed)", self.stride_code)
        self.assertIn("local groundSpeed = speed", self.stride_code)
        self.assertIn("(magnitude / step) / MovePose.cycleDistance(speed, direction)", self.stride_code)
        for jittered in (16.5, 17.9, 18.0, 18.8, 20.5, 23.5, 24.7, 25.2, 26.0, 27.4):
            gear = self.model.gear_speed(jittered)
            self.assertIn(gear, (18.0, 26.0), f"{jittered} did not lock to a gear")
        self.assertEqual(18.0, self.model.gear_speed(18.6))
        self.assertEqual(26.0, self.model.gear_speed(25.4))

        targets = {
            ("forward", 18.0): (4.3, 4.5),
            ("forward", 26.0): (5.0, 5.3),
            ("back", 18.0): (5.7, 6.1),
            ("backLeft", 18.0): (5.3, 5.7),
        }
        for (direction, speed), (low, high) in targets.items():
            play_bias = {"forward": {18.0: 4.23, 26.0: 5.47}, "back": {18.0: 5.60},
                         "backLeft": {18.0: 5.95}}[direction][speed]
            old = jitter_run(self.rig, self.model, direction, speed, 1.6, gear_lock=False)
            new = jitter_run(self.rig, self.model, direction, speed, 1.6, gear_lock=True)
            # The old smooth-speed stride: jitter around walk/back/back-diagonal lowers cadence,
            # jitter around sprint raises it - the same direction as the Play read.
            if speed == 18.0:
                self.assertLess(old["cadence"], new["cadence"] - 0.01,
                                f"{direction}: jitter control must bias cadence low like Play {play_bias}")
            else:
                self.assertGreater(old["cadence"], new["cadence"] + 0.005,
                                   f"{direction}: jitter control must bias sprint cadence high like Play {play_bias}")
            self.assertGreater(old["worst_drift"], 0.02,
                               f"{direction} {speed}: jitter control must slide like Play {play_bias}")
            self.assertLessEqual(new["worst_drift"], 0.02,
                                 f"{direction} {speed}: locked stride still slides {new['worst_drift']:.3f}")
            self.assertGreaterEqual(new["cadence"], low, f"{direction} {speed}: cadence {new['cadence']:.2f} low")
            self.assertLessEqual(new["cadence"], high, f"{direction} {speed}: cadence {new['cadence']:.2f} high")

        # The locked stride keeps the already-passing walk row and fixes the sprint contact/sole row.
        walk = jitter_run(self.rig, self.model, "forward", 18.0, 0.0, gear_lock=True, seconds=3.0)
        sprint = jitter_run(self.rig, self.model, "forward", 26.0, 0.0, gear_lock=True, seconds=3.0)
        self.assertGreaterEqual(walk["share"], 0.70)
        self.assertGreaterEqual(walk["sole_peak"], 0.88)
        self.assertLessEqual(walk["sole_peak"], 1.18)
        self.assertAlmostEqual(2.04, contact_torso(self.rig, self.model, "forward", 18.0), delta=0.15)
        self.assertAlmostEqual(2.51, contact_torso(self.rig, self.model, "forward", 26.0), delta=0.15)
        self.assertGreaterEqual(sprint["sole_peak"], 0.88)
        self.assertLessEqual(sprint["sole_peak"], 1.18)

    # ------------------------------------------------------------------ torso compensation
    def test_torso_compensation_restores_contact_sole_and_rotated_shot05_rows(self) -> None:
        self.assertIn("RootJoint", self.stride_code)
        self.assertIn("torsoRel", self.stride_code)
        self.assertIn("PointToObjectSpace(restAnchor)", self.stride_code)
        self.assertIn("VectorToObjectSpace(dirRoot)", self.stride_code)
        pin = self.stride_code[self.stride_code.index("local function pinHips"):self.stride_code.index("local pinEvent")]
        self.assertIn("joint.C0 =", pin, "the compensated hip C0 must be written in PreSimulation")
        self.assertIn("joint.Transform = CFrame.identity", pin)
        # Hips only: RootJoint is read for its clip Transform, never written; no other joint.
        self.assertNotIn("rootJoint.C0 =", pin)
        self.assertNotIn("rootJoint.Transform =", pin)
        for forbidden in ("Right Shoulder", "Left Shoulder", "Neck", "R15"):
            self.assertNotIn(forbidden, self.stride_code)

        # Pitch 5 walk / 15 sprint: the old torso-frame write loses planted lock and sprint sole;
        # the compensated root-frame write lands on the clip targets.
        old_walk = jitter_run(self.rig, self.model, "forward", 18.0, 0.0, gear_lock=False,
                              seconds=3.0, torso_pitch=5.0, torso_bob=0.03, compensated=False)
        new_walk = jitter_run(self.rig, self.model, "forward", 18.0, 0.0, gear_lock=True,
                              seconds=3.0, torso_pitch=5.0, torso_bob=0.03, compensated=True)
        old_sprint = jitter_run(self.rig, self.model, "forward", 26.0, 0.0, gear_lock=False,
                                seconds=3.0, torso_pitch=15.0, torso_bob=0.03, compensated=False)
        new_sprint = jitter_run(self.rig, self.model, "forward", 26.0, 0.0, gear_lock=True,
                                seconds=3.0, torso_pitch=15.0, torso_bob=0.03, compensated=True)
        self.assertGreater(old_sprint["worst_drift"], 0.02,
                           "pitched torso control must slide like the Play 0.0592 sprint read")
        self.assertLess(old_sprint["sole_peak"], 0.88,
                        "pitched torso control must fall below the 0.848 sprint sole read")
        self.assertLessEqual(new_walk["worst_drift"], 0.02)
        self.assertLessEqual(new_sprint["worst_drift"], 0.02)
        self.assertGreaterEqual(new_walk["share"], 0.70)
        self.assertGreaterEqual(new_sprint["share"], 0.70)
        self.assertGreaterEqual(new_walk["sole_peak"], 0.88)
        self.assertLessEqual(new_walk["sole_peak"], 1.18)
        self.assertGreaterEqual(new_sprint["sole_peak"], 0.88)
        self.assertLessEqual(new_sprint["sole_peak"], 1.18)

        # Shot 05 rotated camera rows: W+A forwardLeft walk 1.788-2.088 (Play 1.704),
        # S+A backLeft walk 1.482-1.782 (Play 1.804). Target is exact with compensation.
        for direction, speed, pitch, low, high in (
                ("forwardLeft", 18.0, 5.0, 1.788, 2.088),
                ("forwardLeft", 26.0, 15.0, 2.24, 2.53),
                ("backLeft", 18.0, 5.0, 1.482, 1.782),
                ("back", 18.0, 5.0, 1.38, 1.68),
                ("forward", 18.0, 5.0, 1.85, 2.15)):
            measured = contact_torso(self.rig, self.model, direction, speed, pitch, compensated=True)
            self.assertGreaterEqual(measured, low, f"{direction} {speed}: contact {measured:.3f} low")
            self.assertLessEqual(measured, high, f"{direction} {speed}: contact {measured:.3f} high")

    # ------------------------------------------------------------------ sprint start ease
    def test_sprint_pose_speed_ease_is_0_45_seconds(self) -> None:
        self.assertEqual(0.45, self.model.ease_seconds("sprint"))
        self.assertEqual(0.14, self.model.ease_seconds("speed"))
        needle = ("local speedEase = if (sprint or sprintInput) and speed > (state.speed or 0) "
                  "then MovePose.EASE.sprint else MovePose.EASE.speed")
        self.assertIn(needle, self.pose_code)
        self.assertIn("state.speed = MovePose.ease(state.speed or 0, speed, dt, speedEase)", self.pose_code)

        def ninety_percent_time(start: float, target: float, *, sprint: bool, sprint_input: bool, dt=1.0/60.0):
            value = start
            for frame in range(1, 180):
                speeding_up = target > value
                if (sprint or sprint_input) and speeding_up:
                    seconds = self.model.ease_seconds("sprint")
                else:
                    seconds = self.model.ease_seconds("speed")
                value = self.model_alpha(value, target, dt, seconds)
                if abs(value - start) >= 0.9 * abs(target - start):
                    return frame * dt
            return float("inf")

        sprint_start = ninety_percent_time(18.0, 26.0, sprint=True, sprint_input=True)
        shift_only = ninety_percent_time(18.0, 26.0, sprint=False, sprint_input=True)
        walk_start = ninety_percent_time(0.0, 18.0, sprint=False, sprint_input=False)
        slowing = ninety_percent_time(26.0, 18.0, sprint=True, sprint_input=False)
        self.assertAlmostEqual(0.45, sprint_start, delta=0.02,
                               msg=f"sprint pose speed start takes {sprint_start:.3f} s, target 0.45")
        self.assertAlmostEqual(0.45, shift_only, delta=0.02)
        self.assertAlmostEqual(0.14, walk_start, delta=0.02, msg="walk start ease must stay 0.14 s")
        self.assertAlmostEqual(0.14, slowing, delta=0.02, msg="slowing down stays the 0.14 s ease")

    @staticmethod
    def model_alpha(value: float, target: float, dt: float, seconds: float) -> float:
        alpha = 1.0 - 0.1 ** (dt / seconds) if seconds > 0 else 1.0
        return value + (target - value) * alpha

    # ------------------------------------------------------------------ shot 09 pop / grace
    def test_restore_grace_stops_shot09_one_frame_pop_and_holds_the_pose(self) -> None:
        self.assertIn("MoveStride.GRACE_SECONDS =", self.stride_code)
        grace = float(re.search(r"MoveStride\.GRACE_SECONDS = ([\d.]+)", self.stride_code).group(1))
        self.assertGreaterEqual(grace, 0.08)
        self.assertLessEqual(grace, 0.20)
        self.assertIn("humanoid.MoveDirection", self.stride_code)
        self.assertIn("state.graceLeft", self.stride_code)
        gate = self.stride_code[self.stride_code.index("if speed < MoveStride.QUIET_SPEED"):
                               self.stride_code.index("local lateral = flat:Dot(flatRight)")]
        self.assertIn("state.active", gate, "the quiet/gate branch must check the active gait")
        self.assertIn("holding", gate, "the quiet/gate branch must hold only while the stick is held")
        self.assertIn("state.graceLeft = math.max(0, state.graceLeft - step)", gate)
        self.assertIn("state.graceLeft = MoveStride.GRACE_SECONDS", self.stride_code)
        self.assertIn("entry.graceLeft = 0", self.stride_code)

        # S walk: forward -> back row through a quiet/gate dip, raw one-frame foot offset jump.
        old_s_gate, old_s = pop_sequence(self.rig, self.model, "back", 18.0, grace=False)
        new_s_gate, new_s = pop_sequence(self.rig, self.model, "back", 18.0, grace=True)
        old_sa_gate, old_sa = pop_sequence(self.rig, self.model, "backLeft", 18.0, grace=False)
        new_sa_gate, new_sa = pop_sequence(self.rig, self.model, "backLeft", 18.0, grace=True)
        self.assertGreater(old_s_gate, 0.6, f"old restore gate pop {old_s_gate:.3f} must reproduce Play ~1.0")
        self.assertGreater(old_sa_gate, 0.6, f"old restore gate pop {old_sa_gate:.3f} must reproduce Play ~0.6")
        self.assertLessEqual(new_s_gate, 0.255 + 1e-9, f"S held gate pop {new_s_gate:.3f} above 0.255")
        self.assertLessEqual(new_sa_gate, 0.204 + 1e-9, f"SA held gate pop {new_sa_gate:.3f} above 0.204")
        self.assertLess(new_s, old_s * 0.6, f"S run pop {new_s:.3f} must drop well below old {old_s:.3f}")
        self.assertLess(new_sa, old_sa * 0.6, f"SA run pop {new_sa:.3f} must drop well below old {old_sa:.3f}")
        # The held frames keep the gait active and the hips pinned (no restore/stock pose).
        pin = self.stride_code[self.stride_code.index("local function pinHips"):self.stride_code.index("local pinEvent")]
        self.assertIn("if not state or not state.active then", pin)
        hold = gate[gate.index("if state.active"):gate.index("restore(state, true)")]
        self.assertNotIn("restore(state, true)", hold)
        self.assertNotIn("state.active = false", hold)

    # ------------------------------------------------------------------ shot 11 provenance
    def test_shot11_still_overexposure_is_laptop_capture_not_repo_flash(self) -> None:
        pickaxe = strip_comments(PICKAXE.read_text(encoding="utf-8"))
        self.assertRegex(pickaxe, r"flash\s*=\s*false")
        juice = strip_comments(JUICE.read_text(encoding="utf-8"))
        self.assertIn('Juice.on("flash")', juice)
        # The tested commit 8231eeb9 already had flash=false; the GemGrade post is global and
        # other shots read fine, so the leftover white stills are the laptop proof capture.
        cavern = strip_comments(CAVERN.read_text(encoding="utf-8"))
        self.assertIn("bloom.Intensity = 0.16", cavern)
        self.assertIn("bloom.Threshold = 1.75", cavern)
        self.assertTrue(REPORT.is_file(), "docs report for gait pass 2 is missing")
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("Shot 11", "overexposed", "PickaxeJuice", "flash = false", "laptop"):
            self.assertIn(needle, report, "the report must record the shot 11 provenance: " + needle)

    # ------------------------------------------------------------------ docs/ledger/board
    def test_report_proof_ledger_and_board_record_gait_r3_test_only(self) -> None:
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-PLAY-FIX-R3-PASS2.md is missing")
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("TEST ONLY", "bd8442aa", "8231eeb9", "0.0413", "0.0592", "0.0636", "4.23",
                       "5.47", "5.60", "5.95", "0.848", "1.704", "1.804", "1.018", "0.618",
                       "0.255", "0.204", "0.45", "STRIDE_GEAR", "RootJoint", "GRACE_SECONDS",
                       "PreSimulation", "no Studio Play", "owner call"):
            self.assertIn(needle, report, "gait R3 report is missing " + needle)
        ledger = LEDGER.read_text(encoding="utf-8")
        rows = [line for line in ledger.splitlines() if line.startswith("| gait R3 |")]
        self.assertGreaterEqual(len(rows), 6, "docs/PROOF-LEDGER.md is missing gait R3 rows")
        for row in rows:
            self.assertTrue(row.rstrip().endswith("| TEST ONLY |"), "gait R3 row must stay TEST ONLY: " + row)
        board = BOARD.read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; gait r3", board.lower())


if __name__ == "__main__":
    unittest.main()
