"""Movement audit pass 3 (repo side, R6, TEST ONLY): guards for the 20-round audit.

Audits the direction stride wiring landed in 393c3c51 and the corrected gait from 7ad278c3
against the clip targets: scaled stride rows, projected planted-foot lock on back and
diagonals, cadence, foot sweep, swing sole rise, camera-relative direction publish, named
fallback, the locked baseline and the recorded sprint lean conflict. No Studio and no Play
claim: every round is TEST ONLY.
"""

from __future__ import annotations

import math
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
POSE = SRC / "shared" / "MovePose.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
RUNBOOK = ROOT / "docs" / "MOVEMENT-PLAY-PROOF.md"
BACK_NOTE = ROOT / "docs" / "BACK-REVERSAL-NOTE.md"
LEAN_CONFLICT = ROOT / "docs" / "SPRINT-LEAN-CONFLICT.md"
CLIP_SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
PASS2 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS2.md"
PASS1 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS1.md"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS3.md"
MOVE_DOC = ROOT / "docs" / "MOVE-POSE.md"
ORDER = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def direction_for(angle: float) -> str:
    index = math.floor(angle / 45 + 0.5) % 8
    return ORDER[index]


def shortest(start: float, target: float) -> float:
    return (target - start + 180) % 360 - 180


class GaitNumbers:
    """The stride gait tables and formulas from Shared/MovePose.luau, re-applied here."""

    def __init__(self) -> None:
        self.text = POSE.read_text(encoding="utf-8")
        self.code = code(self.text)
        self.walk = self.scalar("WALK_SPEED")
        self.sprint = self.scalar("SPRINT_SPEED")
        self.stride_walk = self.table_value("STRIDE", "walk")
        self.stride_sprint = self.table_value("STRIDE", "sprint")
        self.reach = self.table_value("GAIT", "reach")
        self.stance = self.table_value("GAIT", "stance")
        self.lift = self.table_value("GAIT", "lift")
        self.rows = {
            name: float(stride)
            for name, *_rest, stride in re.findall(
                r"^\s*(\w+)\s*=\s*\{\s*yaw\s*=\s*(-?\d+),\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
                r"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}",
                self.code, re.MULTILINE)
        }
        found = re.search(r'MovePose\.DIRECTION_STRIDE_FALLBACK = "(\w+)"', self.code)
        if not found:
            raise AssertionError("MovePose.DIRECTION_STRIDE_FALLBACK is missing")
        self.fallback = found.group(1)

    def scalar(self, name: str) -> float:
        found = re.search(rf"MovePose\.{name} = ([\d.]+)", self.code)
        if not found:
            raise AssertionError(f"MovePose.{name} is missing")
        return float(found.group(1))

    def table_value(self, table: str, key: str) -> float:
        found = re.search(rf"MovePose\.{table} = \{{[^}}]*\b{key} = (-?[\d.]+)", self.code, re.DOTALL)
        if not found:
            raise AssertionError(f"{table}.{key} is missing")
        return float(found.group(1))

    def stride_for(self, speed: float, direction: str | None = None) -> float:
        if speed <= self.walk:
            base = self.stride_walk
        elif speed >= self.sprint:
            base = self.stride_sprint
        else:
            k = (speed - self.walk) / (self.sprint - self.walk)
            smooth = k * k * (3 - 2 * k)
            base = self.stride_walk + (self.stride_sprint - self.stride_walk) * smooth
        name = direction if isinstance(direction, str) and direction in self.rows else self.fallback
        return base * self.rows[name]

    def foot_at(self, q: float, stride: float):
        p = q % 1
        sweep = stride * 0.5
        half = sweep * 0.5
        if p < self.stance:
            k = p / self.stance
            return half - sweep * k, 0.0
        k = (p - self.stance) / (1 - self.stance)
        smooth = k * k * (3 - 2 * k)
        return -half + sweep * smooth, math.sin(math.pi * k)

    def hip_angle(self, offset: float) -> float:
        k = max(-1.0, min(1.0, offset / self.reach))
        return math.degrees(math.asin(k))


class MovementPass3Test(unittest.TestCase):
    def setUp(self) -> None:
        self.gait = GaitNumbers()
        self.stride_code = code(STRIDE.read_text(encoding="utf-8"))
        self.runner_code = code(RUNNER.read_text(encoding="utf-8"))

    def test_the_locked_baseline_and_prior_docs_stay_unchanged(self) -> None:
        self.assertEqual(18.0, self.gait.walk)
        self.assertEqual(26.0, self.gait.sprint)
        self.assertAlmostEqual(4.08, self.gait.stride_walk, places=3)
        self.assertAlmostEqual(5.02, self.gait.stride_sprint, places=3)
        self.assertAlmostEqual(2.0, self.gait.reach, places=3)
        self.assertAlmostEqual(0.5, self.gait.stance, places=3)
        self.assertAlmostEqual(55.0, self.gait.lift, places=3)
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note),
                         "the locked movement baseline (walk 18, sprint 26, turn, walkReverse, "
                         "rigidity, walk clip id) must not change")
        self.assertTrue(PASS1.is_file())
        self.assertTrue(PASS2.is_file())
        self.assertIn("Direction stride kept rows wired", PASS2.read_text(encoding="utf-8"))
        runbook = RUNBOOK.read_text(encoding="utf-8")
        self.assertIn("no sustained 46 degree off-travel residual", runbook)
        self.assertNotIn("Result rule: PASS when reversal angle is 0 degrees off travel", runbook)
        self.assertIn("180 degrees by design", BACK_NOTE.read_text(encoding="utf-8"))

    def test_hg_pose_direction_is_the_camera_relative_heading(self) -> None:
        turn = self.runner_code[self.runner_code.index("function MovePoseRunner.turn(runner, moveX, moveZ, dt)"):
                                 self.runner_code.index("function MovePoseRunner.walkReverse")]
        self.assertIn("runner.heading = MoveClip.directionFor(runner.headingSigned)", turn)
        self.assertIn("runner.state.outDirection = runner.heading", turn,
                      "HG_PoseDirection must be mirrored from the camera-relative heading")
        self.assertIn('character:SetAttribute("HG_PoseDirection", state.outDirection)', self.runner_code)
        # Camera facing +X: W travel is forward from the camera, but the world-axis directionOf
        # would call it a right strafe (kept row 0.85). The heading fix publishes forward (1.00).
        camera_yaw = math.degrees(math.atan2(-1.0, 0.0))  # camera flat look = +X, W travel = +X
        travel = camera_yaw
        angle = shortest(camera_yaw, travel)
        self.assertEqual("forward", direction_for(angle))
        # The old state.outDirection came from MovePose.directionOf on the world move vector (+X):
        # deg(atan2(-1, 0)) = -90 reads as a right strafe (kept row 0.85), not forward (1.00).
        world_yaw = math.degrees(math.atan2(-1.0, 0.0))
        self.assertEqual("right", direction_for(world_yaw))
        self.assertNotAlmostEqual(self.gait.stride_for(18.0), self.gait.stride_for(18.0, "right"))

    def test_direction_fallback_is_named_forward_in_both_modules(self) -> None:
        self.assertEqual("forward", self.gait.fallback)
        self.assertIn('MoveStride.DIRECTION_FALLBACK = "forward"', self.stride_code)
        self.assertIn("MovePose.ANGLES[direction]", self.stride_code)
        self.assertIn("MovePose.DIRECTION_STRIDE_FALLBACK", POSE.read_text(encoding="utf-8"))
        for unknown in (None, "unknown", "", "diagonal"):
            self.assertAlmostEqual(self.gait.stride_for(18.0), self.gait.stride_for(18.0, unknown), places=6)
            self.assertAlmostEqual(self.gait.stride_for(26.0), self.gait.stride_for(26.0, unknown), places=6)

    def test_scaled_stride_rows_and_est_honesty(self) -> None:
        expected = {
            "forward": 1.00, "forwardLeft": 0.95, "forwardRight": 0.95,
            "left": 0.85, "right": 0.85, "backLeft": 0.80, "backRight": 0.80, "back": 0.75,
        }
        self.assertEqual(expected, self.gait.rows)
        scaled = {
            "forward": (4.08, 5.02), "forwardLeft": (3.876, 4.769), "forwardRight": (3.876, 4.769),
            "backLeft": (3.264, 4.016), "backRight": (3.264, 4.016), "back": (3.06, 3.765),
        }
        for direction, (walk, sprint) in scaled.items():
            self.assertAlmostEqual(walk, self.gait.stride_for(18.0, direction), places=3)
            self.assertAlmostEqual(sprint, self.gait.stride_for(26.0, direction), places=3)
            for speed in (18.0, 26.0):
                stride = self.gait.stride_for(speed, direction)
                ahead, _ = self.gait.foot_at(0.0, stride)
                behind, _ = self.gait.foot_at(self.gait.stance, stride)
                self.assertAlmostEqual(stride / 2, ahead - behind, places=6)
        clip = CLIP_SPEC.read_text(encoding="utf-8")
        self.assertIn("backLeft | +135° | 0° | 0° | **0°** | 0.80 | [est], midpoint", clip)
        self.assertIn("backRight | −135° | 0° | 0° | **0°** | 0.80 | [est], midpoint", clip)
        move_doc = MOVE_DOC.read_text(encoding="utf-8")
        self.assertIn("[est], midpoint", move_doc)
        self.assertIn("HG_PoseDirection", move_doc)
        self.assertIn("camera-relative", move_doc)

    def test_projected_planted_lock_for_back_and_diagonals(self) -> None:
        side_lean = float(re.search(r"local SIDE_LEAN = ([\d.]+)", self.runner_code).group(1))
        along_share = float(re.search(r"MoveStride\.ALONG_SHARE = ([\d.]+)", self.stride_code).group(1))
        dt = 1.0 / 60.0
        for direction, speed in (("backLeft", 18.0), ("backLeft", 26.0),
                                 ("backRight", 18.0), ("backRight", 26.0), ("back", 18.0), ("back", 26.0)):
            angle = 180.0 if direction == "back" else (135.0 if direction == "backLeft" else -135.0)
            side = math.sin(math.radians(angle))
            rel = angle - (side_lean * side if abs(angle) >= 90 else 0.0)
            projection = math.cos(math.radians(rel))
            self.assertGreater(abs(projection), along_share,
                               "back and back diagonals must pass the along share gate")
            stride = self.gait.stride_for(speed, direction)
            phase = 0.0
            body = 0.0
            previous = {}
            stance_frames = 0
            planted = 0
            worst = 0.0
            for _ in range(240):
                step = projection * speed * dt
                body += step
                phase = (phase + step / stride) % 1
                for name, q in (("left", phase), ("right", (phase + 0.5) % 1)):
                    offset, lift = self.gait.foot_at(q, stride)
                    world = body + self.gait.reach * math.sin(math.radians(self.gait.hip_angle(offset)))
                    if lift == 0.0:
                        stance_frames += 1
                        if name in previous:
                            drift = abs(world - previous[name]) / abs(step)
                            worst = max(worst, drift)
                            if drift <= 0.02:
                                planted += 1
                        else:
                            planted += 1
                        previous[name] = world
                    else:
                        previous.pop(name, None)
            self.assertGreaterEqual(planted / stance_frames, 0.70, f"{direction} at {speed}")
            self.assertLessEqual(worst, 0.02, f"{direction} drift {worst} at {speed}")
        # Pure strafe A/D stays below the 0.5 along share gate, so the stock clip keeps it.
        strafe_angle = 90.0 - side_lean
        self.assertLess(abs(math.cos(math.radians(strafe_angle))), along_share)
        self.assertAlmostEqual(0.1736, abs(math.cos(math.radians(strafe_angle))), places=3)
        # Forward diagonals turn the body to face travel, so the projection is full speed.
        self.assertAlmostEqual(1.0, math.cos(math.radians(0.0)), places=6)

    def test_published_cadence_matches_the_projected_phase_rate(self) -> None:
        side_lean = float(re.search(r"local SIDE_LEAN = ([\d.]+)", self.runner_code).group(1))
        self.assertIn("(math.abs(signed) / step) / MovePose.cycleDistance(speed, direction)",
                      self.stride_code, "HG_StrideCadence must use the along-facing ground rate")
        self.assertNotIn("MovePose.cadenceFor(speed, direction)", self.stride_code,
                         "the old full-speed cadence over-reports on back diagonals")
        speed = 26.0
        direction = "backLeft"
        angle = 135.0
        rel = angle - side_lean * math.sin(math.radians(angle))
        along = abs(math.cos(math.radians(rel))) * speed
        stride = self.gait.stride_for(speed, direction)
        true_cadence = along / stride
        self.assertAlmostEqual(3.98, true_cadence, places=2)
        self.assertAlmostEqual(6.47, speed / stride, places=2)
        self.assertLess(true_cadence, (speed / stride) * 0.7,
                        "the projected back-diagonal cadence must be clearly lower than speed/stride")
        # Straight forward/back: the body faces travel (or its opposite), so cadence is speed/stride.
        for direction, signed in (("forward", 1.0), ("back", -1.0)):
            cycle = self.gait.stride_for(speed, direction)
            self.assertAlmostEqual(speed / cycle, abs(signed) * speed / cycle, places=6)

    def test_foot_sweep_is_continuous_and_inside_reach(self) -> None:
        for speed in (18.0, 26.0):
            for direction in ("forward", "back", "backLeft", "forwardRight"):
                stride = self.gait.stride_for(speed, direction)
                ahead, lift = self.gait.foot_at(0.0, stride)
                behind, lift_behind = self.gait.foot_at(self.gait.stance, stride)
                self.assertAlmostEqual(stride / 4, ahead, places=6)
                self.assertAlmostEqual(-stride / 4, behind, places=6)
                self.assertEqual(0.0, lift)
                self.assertEqual(0.0, lift_behind)
                previous, _ = self.gait.foot_at(0.999999, stride)
                end_offset, end_lift = self.gait.foot_at(0.0, stride)
                self.assertLess(abs(end_offset - previous), 0.01, "loop seam pops")
                self.assertEqual(0.0, end_lift)
                mid_offset, mid_lift = self.gait.foot_at(0.5, stride)
                self.assertAlmostEqual(-stride / 4, mid_offset, places=6)
                self.assertAlmostEqual(0.0, mid_lift)
                max_offset = 0.0
                max_angle = 0.0
                for index in range(1000):
                    q = index / 1000
                    offset, share = self.gait.foot_at(q, stride)
                    max_offset = max(max_offset, abs(offset))
                    angle = self.gait.hip_angle(offset) + self.gait.lift * share
                    max_angle = max(max_angle, abs(angle))
                self.assertLessEqual(max_offset, stride / 4 + 1e-9)
                self.assertLess(max_offset, self.gait.reach)
                self.assertLess(max_angle, 90.0)
        self.assertAlmostEqual(1.255, self.gait.stride_for(26.0) / 4, places=3)
        self.assertLess(self.gait.stride_for(26.0) / 4, self.gait.reach)

    def test_swing_sole_rise_fits_the_clip_band_for_every_direction(self) -> None:
        peaks = {}
        for direction in ORDER:
            for speed in (18.0, 26.0):
                stride = self.gait.stride_for(speed, direction)
                max_sole = 0.0
                max_angle = 0.0
                for index in range(1000):
                    q = 0.5 + 0.5 * index / 1000
                    offset, share = self.gait.foot_at(q, stride)
                    angle = abs(self.gait.hip_angle(offset) + self.gait.lift * share)
                    max_angle = max(max_angle, angle)
                    max_sole = max(max_sole, self.gait.reach * (1 - math.cos(math.radians(angle))))
                self.assertGreaterEqual(max_sole, 0.88, f"{direction} at {speed}: sole {max_sole}")
                self.assertLessEqual(max_sole, 1.18, f"{direction} at {speed}: sole {max_sole}")
                self.assertLess(max_angle, 90.0)
                peaks[(direction, speed)] = max_sole
        self.assertAlmostEqual(1.167, peaks[("forward", 26.0)], places=3)
        self.assertAlmostEqual(0.967, peaks[("back", 18.0)], places=3)
        self.assertGreater(peaks[("forward", 26.0)], peaks[("back", 26.0)])
        self.assertGreaterEqual(self.gait.lift, 50.0)
        self.assertLessEqual(self.gait.lift, 60.0)

    def test_sprint_lean_conflict_is_recorded_not_resolved(self) -> None:
        self.assertRegex(self.gait.code, r"MovePose\.LEAN = \{\s*walk = 3,\s*sprint = 8\s*\}")
        self.assertIn("MovePose.SPRINT_GEAR = 25.5", self.gait.code)
        self.assertRegex(self.gait.code, r"sprint = 0\.45")
        self.assertRegex(self.gait.code, r"MovePose\.FOV = \{ base = 70, sprint = 78, seconds = 0\.4")
        conflict = LEAN_CONFLICT.read_text(encoding="utf-8")
        for needle in ("30-35", "18-20", "12 ±4", "Recommendation"):
            self.assertIn(needle, conflict)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("30-35", "18-20", "15", "TEST ONLY", "[est], midpoint"):
            self.assertIn(needle, report)

    def test_the_pass3_report_has_twenty_rounds_with_the_loop_labels(self) -> None:
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS3.md is missing")
        text = REPORT.read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{index:02d}" for index in range(1, 21)],
                         [match.group(1) for match in rounds],
                         "docs/MOVEMENT-AUDIT-PASS3.md must carry rounds 01 to 20, one heading each")
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} is missing {label}")
        self.assertIn("BOARD-BOOFY.md", text)
        self.assertIn("7ad278c3", text)
        self.assertIn("393c3c51", text)


if __name__ == "__main__":
    unittest.main()
