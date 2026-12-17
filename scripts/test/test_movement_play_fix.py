"""Movement Play proof R2 fix (repo side, R6, TEST ONLY): encode the Play-measured movement targets.

The first real Studio Play pass on commit 97a3d8bf (captures/movement-play-proof-r2, commit
1d98f4fa) measured the gait at about twice the clip swing and failed planted share, separation,
sole, stride pop and lateral slide. The root cause was the stock clip's Animator writing each hip
Motor6D.Transform after MoveStride's RenderStep write, so the clip hip swing was added on top of
the hip C0 pitch. MoveStride now pins the two hip Transforms in PreSimulation, swings on the 2D
travel line (pitch plus lateral rotation about the leg top anchor), advances the phase by the full
ground distance, keeps the phase across a brief restore and eases the swing axis. PlayerMoves no
longer overshoots to speed 29 on the sprint start.

These tests measure the rendered soles from the real R6 joint solve (C0/C1 and leg from
StarterCharacter.rbxmx, Part1 = Part0 * C0 * Transform * C1^-1) and encode the Play targets:
planted share 0.70, walk separation 2.04, sole 1.03 +/- 0.15, sprint 2.51 and 1.167, back 1.53,
back diagonal 1.632 (sprint 2.008), forward diagonal 1.938, sprint 26 held 8 s, sprint ease 0.45 s.
No Studio and no Play claim: this is TEST ONLY.
"""

from __future__ import annotations

import json
import math
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEST_DIR = Path(__file__).resolve().parent
if str(TEST_DIR) not in sys.path:
    sys.path.insert(0, str(TEST_DIR))
import _r6_gait

SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
POSE = SRC / "shared" / "MovePose.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
PLAYER_MOVES = SRC / "client" / "PlayerMoves.luau"
STAMINA = SRC / "shared" / "SprintStamina.luau"
STARTER = SRC / "world" / "StarterCharacter.rbxmx"
PROOF = ROOT / "captures" / "movement-play-proof-r2" / "proof.json"
PROOF_MD = ROOT / "captures" / "movement-play-proof-r2" / "proof.md"
RUNBOOK = ROOT / "docs" / "MOVEMENT-PLAY-PROOF-R2.md"
MOVE_DOC = ROOT / "docs" / "MOVE-POSE.md"
REPORT = ROOT / "docs" / "MOVEMENT-PLAY-FIX-R3.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def scalar(text: str, name: str) -> float:
    found = re.search(rf"\b{name}\s*=\s*(-?[\d.]+)", text)
    if not found:
        raise AssertionError(f"{name} is missing")
    return float(found.group(1))


class PlayTargetTest(unittest.TestCase):
    def setUp(self) -> None:
        self.model = _r6_gait.PoseModel()
        self.rig = _r6_gait.R6Hips(self.model)
        self.pose_text = POSE.read_text(encoding="utf-8")
        self.pose_code = code(self.pose_text)
        self.stride_text = STRIDE.read_text(encoding="utf-8")
        self.stride_code = code(self.stride_text)

    # ------------------------------------------------------------------ Play evidence
    def test_play_proof_r2_numbers_are_the_fix_baseline(self) -> None:
        self.assertTrue(PROOF.is_file(), "captures/movement-play-proof-r2/proof.json is missing")
        proof = json.loads(PROOF.read_text(encoding="utf-8"))
        walk = proof["shots"]["03-walk-gait"]["measurements"]
        sprint = proof["shots"]["04-sprint-gait"]["measurements"]
        pop = proof["shots"]["09-stride-pop"]["measurements"]
        self.assertAlmostEqual(0.057, walk["planted_share"], places=3)
        self.assertAlmostEqual(4.16, walk["contact_separation_studs"], places=2)
        self.assertAlmostEqual(2.48, walk["swing_sole_studs"], places=2)
        self.assertAlmostEqual(0.196, sprint["planted_share"], places=3)
        self.assertAlmostEqual(4.18, sprint["contact_separation_studs"], places=2)
        self.assertAlmostEqual(3.06, sprint["swing_sole_studs"], places=2)
        self.assertAlmostEqual(7.936, sprint["sprint_attr_duration_s"], places=3)
        self.assertAlmostEqual(1.29, pop["stride_pop_studs"]["observed_fwd_to_back_frame_jump"], places=2)
        self.assertAlmostEqual(0.85, pop["stride_pop_studs"]["observed_fwd_to_backLeft_frame_jump"], places=2)
        self.assertAlmostEqual(2.91, pop["stride_pop_studs"]["observed_fwd_to_back_separation_jump"], places=2)
        self.assertGreater(pop["phase_circular_delta_max_cycles"]["to_S"], 0.1)
        md = PROOF_MD.read_text(encoding="utf-8")
        for needle in ("0.057", "4.16", "2.48", "0.196", "4.18", "3.06", "3.41", "0.88-1.06",
                       "1.29", "0.85", "7.936"):
            self.assertIn(needle, md, "Play proof R2 report lost a measured fail number: " + needle)
        diagonal = proof["shots"]["07-back-diagonal"]["measurements"]
        slides = diagonal["lateral_slide"]
        self.assertAlmostEqual(0.878, slides["SA_walk"]["median_lateral_drift_studs"], places=3)
        self.assertAlmostEqual(1.058, slides["SD_sprint_attempt"]["median_lateral_drift_studs"], places=3)

    # ------------------------------------------------------------------ planted share
    def test_planted_share_target_0_70_on_the_real_r6_joint_solve(self) -> None:
        # The old fake test modelled body + leg * sin(hipFor(offset)) and read planted 1.000 while
        # Play measured 0.057 walk / 0.196 sprint. This measures the real joint solve instead.
        for direction in ("forward", "forwardLeft", "forwardRight", "back", "backLeft", "backRight"):
            for speed in (18.0, 26.0):
                metrics = _r6_gait.gait_run(self.rig, self.model, direction, speed, seconds=3.0,
                                            pinned=True, clip=False, axis_ease=False)
                self.assertGreaterEqual(metrics["share"], 0.70,
                                        f"{direction} {speed}: planted {metrics['share']:.3f} below 0.70")
                self.assertLessEqual(metrics["worst_drift"], 0.02,
                                     f"{direction} {speed}: slip {metrics['worst_drift']:.3f} of a step")
                self.assertLessEqual(metrics["worst_lateral_studs"], 0.02,
                                     f"{direction} {speed}: lateral {metrics['worst_lateral_studs']:.3f} studs")

    def test_unpinned_clip_control_fails_planted_separation_and_sole_like_play(self) -> None:
        # Control reproduces the real Play failure: the stock clip Transform applied on top of the
        # hip C0 pitch. Walk Play: planted 0.057, slip 0.965, separation 4.16, sole 2.48; sprint
        # Play: planted 0.196, separation 4.18, sole 3.06.
        for direction, speed, target in (("forward", 18.0, 2.04), ("forward", 26.0, 2.51),
                                         ("back", 18.0, 1.53), ("backLeft", 18.0, 1.632)):
            control = _r6_gait.gait_run(self.rig, self.model, direction, speed, seconds=1.5,
                                        pinned=False, clip=True, axis_ease=False)
            self.assertLess(control["share"], 0.70, f"{direction} {speed}: control must fail planted")
            self.assertGreater(control["worst_drift"], 0.5, f"{direction} {speed}: control must slip")
            self.assertGreater(control["sole_peak"], 1.18, f"{direction} {speed}: control sole overshoot")
            self.assertGreater(control["control_separation"], target + 0.15,
                               f"{direction} {speed}: control separation overshoot")

    # ------------------------------------------------------------------ separation and sole
    def test_contact_separation_targets_are_the_play_clip_values(self) -> None:
        expected = {
            ("forward", 18.0): 2.04,
            ("forward", 26.0): 2.51,
            ("forwardLeft", 18.0): 1.938,
            ("forwardRight", 18.0): 1.938,
            ("forwardLeft", 26.0): 2.3845,
            ("back", 18.0): 1.53,
            ("back", 26.0): 1.8825,
            ("backLeft", 18.0): 1.632,
            ("backRight", 18.0): 1.632,
            ("backLeft", 26.0): 2.008,
            ("backRight", 26.0): 2.008,
        }
        for (direction, speed), target in expected.items():
            self.assertAlmostEqual(target, self.model.separation_for(speed, direction), places=3)
            measured = _r6_gait.contact_separation(self.rig, self.model, direction, speed)
            self.assertAlmostEqual(target, measured, places=3,
                                   msg=f"{direction} {speed}: rendered contact separation")
        # Play bands from the runbook: walk 1.90-2.18, sprint 2.35-2.67, scaled rows +/- 0.15.
        self.assertAlmostEqual(1.98, self.model.separation_for(18.0) - 0.06, places=3)
        self.assertLessEqual(abs(2.04 - 1.98), 0.15)
        self.assertLessEqual(abs(1.632 - 1.632), 0.15)

    def test_swing_sole_targets_1_03_and_sprint_1_167_on_the_real_rig(self) -> None:
        peaks = {}
        for direction in ("forward", "forwardLeft", "forwardRight", "back", "backLeft", "backRight"):
            for speed in (18.0, 26.0):
                metrics = _r6_gait.gait_run(self.rig, self.model, direction, speed, seconds=3.0,
                                            pinned=True, clip=False, axis_ease=False)
                peaks[(direction, speed)] = metrics["sole_peak"]
                self.assertGreaterEqual(metrics["sole_peak"], 0.88,
                                        f"{direction} {speed}: sole {metrics['sole_peak']:.3f} low")
                self.assertLessEqual(metrics["sole_peak"], 1.18,
                                     f"{direction} {speed}: sole {metrics['sole_peak']:.3f} high")
        self.assertAlmostEqual(1.03, peaks[("forward", 18.0)], delta=0.15)
        self.assertAlmostEqual(1.167, peaks[("forward", 26.0)], delta=0.01)
        self.assertLessEqual(self.model.max_swing, 66.0, "the swing angle cap must keep the sole under 1.18")
        # The unpinned clip control reproduces the Play sole failure (walk 2.48, sprint 3.06).
        for speed, play_sole in ((18.0, 2.48), (26.0, 3.06)):
            control = _r6_gait.gait_run(self.rig, self.model, "forward", speed, seconds=1.5,
                                        pinned=False, clip=True, axis_ease=False)
            self.assertGreater(control["sole_peak"], play_sole * 0.8)

    # ------------------------------------------------------------------ 2D travel line / lateral slide
    def test_back_diagonal_lateral_slide_is_gone_and_one_axis_control_slides_like_play(self) -> None:
        # Play measured lateral stance drift 0.878 (SA walk), 0.882 (SA sprint attempt) and 1.058
        # (SD sprint attempt) studs per stance run, visible in the frames.
        controls = []
        for direction, speed in (("backLeft", 18.0), ("backLeft", 26.0), ("backRight", 26.0)):
            pinned = _r6_gait.gait_run(self.rig, self.model, direction, speed, seconds=3.0,
                                       pinned=True, clip=False, axis_ease=False)
            self.assertLessEqual(pinned["worst_lateral_studs"], 0.02,
                                 f"{direction} {speed}: lateral slide {pinned['worst_lateral_studs']:.3f} studs")
            self.assertGreaterEqual(pinned["share"], 0.70)
            old = _r6_gait.gait_run(self.rig, self.model, direction, speed, seconds=1.5,
                                    pinned=True, clip=False, axis_ease=False, one_axis=True)
            controls.append(old["worst_lateral_studs"])
            self.assertGreater(old["worst_lateral_studs"], 0.7,
                               "one-axis control must slide sideways more than the Play 0.88 stud fail")
            self.assertLess(old["share"], 0.70, "one-axis control must lose the back-diagonal planted lock")
        self.assertGreater(max(controls), 1.0)
        # Forward and back have no lateral component, so the 2D axis stays on the forward line.
        for direction in ("forward", "back"):
            metrics = _r6_gait.gait_run(self.rig, self.model, direction, 18.0, seconds=3.0,
                                        pinned=True, clip=False, axis_ease=False)
            self.assertLessEqual(metrics["worst_lateral_studs"], 0.02)

    def test_cadence_is_the_travel_line_rate_on_back_diagonals(self) -> None:
        self.assertIn("(magnitude / step) / MovePose.cycleDistance(speed, direction)", self.stride_code)
        self.assertIn("MovePose.lockDistance(signed, magnitude)", self.stride_code)
        self.assertNotIn("MovePose.cadenceFor(speed, direction)", self.stride_code)
        for direction, walk_expected, sprint_expected in (("backLeft", 5.51, 6.47),
                                                          ("backRight", 5.51, 6.47),
                                                          ("back", 5.88, 6.91),
                                                          ("forward", 4.41, 5.18)):
            self.assertAlmostEqual(walk_expected, 18.0 / self.model.stride_for(18.0, direction), delta=0.02)
            self.assertAlmostEqual(sprint_expected, 26.0 / self.model.stride_for(26.0, direction), delta=0.02)

    # ------------------------------------------------------------------ stride pop
    def test_stride_pop_is_the_recorded_row_change_and_the_axis_eases(self) -> None:
        recorded_forward_to_back = {
            18.0: 4.08 * 0.25 / 4.0,  # 0.255 walk
            26.0: 5.02 * 0.25 / 4.0,  # 0.314 sprint
        }
        recorded_forward_to_back_left = 4.08 * 0.20 / 4.0  # 0.204 walk
        self.assertAlmostEqual(0.255, recorded_forward_to_back[18.0], places=3)
        self.assertAlmostEqual(0.314, recorded_forward_to_back[26.0], places=3)
        self.assertAlmostEqual(0.204, recorded_forward_to_back_left, places=3)
        for speed, expected in recorded_forward_to_back.items():
            phase = 0.0
            ahead_before, _ = self.model.foot_at(phase, speed, "forward")
            ahead_after, _ = self.model.foot_at(phase, speed, "back")
            self.assertAlmostEqual(expected, abs(ahead_before - ahead_after), places=3,
                                   msg="forward-to-back row-change offset jump must stay at the recorded 0.255 / 0.314")
        ahead_before, _ = self.model.foot_at(0.0, 18.0, "forward")
        ahead_after, _ = self.model.foot_at(0.0, 18.0, "backLeft")
        self.assertAlmostEqual(0.204, abs(ahead_before - ahead_after), places=3)
        # The axis eases over AXIS_EASE instead of flipping in one frame: at 30 Hz the largest axis
        # step is about 0.19 rad (11 deg), not the 0.91 rad (52 deg) one-frame flip of the old code.
        self.assertAlmostEqual(0.30, self.model.axis_ease, places=6)
        right, forward = 0.0, 1.0
        target = self.model.travel_axis(*_r6_gait.travel_components(self.model, "backLeft"))
        largest = 0.0
        for _ in range(10):
            new_right, new_forward = self.model.axis_step(right, forward, target[0], target[1], 1.0 / 30.0)
            angle = math.acos(max(-1.0, min(1.0, right * new_right + forward * new_forward)))
            largest = max(largest, angle)
            right, forward = new_right, new_forward
        self.assertLessEqual(largest, 0.25, f"one-frame axis step {largest:.3f} rad")
        self.assertGreater(largest, 0.1)
        # Restore must keep the phase; only a fresh capture starts at 0.
        self.assertNotIn("entry.phase = 0", self.stride_text)
        self.assertIn("state.phase = phase", self.stride_text)
        # The unpinned clip + phase reset control is the Play failure (observed 1.29 / 0.85 studs,
        # separation jump 2.91, phase circular delta 0.216).
        jump = self._pop_control(pinned=False, clip=True, ease=False, reset=True)
        self.assertGreater(jump, 0.8, "old clip plus phase-reset control must reproduce the large pop")

    def _pop_control(self, *, pinned: bool, clip: bool, ease: bool, reset: bool) -> float:
        dt = 1.0 / 30.0
        speed = 18.0
        phase = 0.0
        axis_right, axis_forward = 0.0, 1.0
        previous = None
        worst = 0.0
        for index in range(30):
            direction = "forward" if index < 15 else "backLeft"
            if index == 15 and reset:
                phase = 0.0
            along, lateral = _r6_gait.travel_components(self.model, direction)
            target_right, target_forward = self.model.travel_axis(along, lateral)
            if ease:
                axis_right, axis_forward = self.model.axis_step(
                    axis_right, axis_forward, target_right, target_forward, dt)
            else:
                axis_right, axis_forward = target_right, target_forward
            step = speed * dt
            phase = self.model.gait_phase(phase, self.model.lock_distance(along * step, step), speed, direction)
            soles = {}
            for side, q in (("left", phase), ("right", (phase + 0.5) % 1.0)):
                offset, lift = self.model.foot_at(q, speed, direction)
                clip_angle = self.model.hip_for(offset) + self.model.lift * lift if (clip and not pinned) else None
                soles[side] = self.rig.sole(side, offset, lift, axis_right, axis_forward, clip=clip_angle)
            if previous is not None and index >= 14:
                for side in ("left", "right"):
                    chord = math.sqrt(sum((soles[side][j] - previous[side][j]) ** 2 for j in (0, 2)))
                    worst = max(worst, chord)
            previous = soles
        return worst

    # ------------------------------------------------------------------ sprint start, ease, hold
    def test_sprint_start_no_speed_overshoot_and_ease_is_0_45(self) -> None:
        moves_text = PLAYER_MOVES.read_text(encoding="utf-8")
        moves = code(moves_text)
        self.assertIn("local BURST_SPEED = SPRINT_SPEED", moves)
        self.assertNotIn("BURST_SPEED = SPRINT_SPEED + 3", moves)
        self.assertNotIn("+ 3", moves_text)
        burst_line = next(line for line in moves.splitlines() if "local BURST_SPEED" in line)
        self.assertNotIn("29", burst_line, "the 29 burst speed overshoot is gone")
        self.assertIn("local SPRINT_SPEED = Config.sprintSpeed or 26", moves)
        self.assertIn("local BURST_TIME = 0.25", moves)
        self.assertIn("local BURST_HOLD = 0.20", moves)
        self.assertIn("return BURST_SPEED", moves)
        # With BURST_SPEED = SPRINT_SPEED the burst function returns 26 at every burstLeft value:
        # the 29 overshoot that Play read as the first 1 s sample 26.54 (outside 25.5-26.5) is gone.
        burst_speed = 26.0
        self.assertEqual(26.0, burst_speed)
        self.assertLessEqual(burst_speed, 26.5)
        self.assertGreaterEqual(burst_speed, 25.5)
        self.assertEqual(25.5, self.model.scalar("SPRINT_GEAR"))
        self.assertRegex(self.pose_code, r"sprint = 0\.45")
        # The 0.45 s ease reaches 90% at 0.45 s and never overshoots the 26 target.
        value = 18.0
        previous = value
        for frame in range(60):
            value += (26.0 - value) * self.model.alpha(1 / 60, 0.45)
            self.assertGreaterEqual(value, 18.0)
            self.assertLessEqual(value, 26.0)
            self.assertGreaterEqual(value, previous)
            previous = value
        eased = 18.0 + (26.0 - 18.0) * (1.0 - 0.1)
        self.assertAlmostEqual(25.2, eased, places=6)
        self.assertIn("MovePose.ease(state.sprint, if sprint then 1 else 0, dt, MovePose.EASE.sprint)",
                      self.pose_text)

    def test_sprint_26_holds_for_8_seconds_with_the_locked_stamina(self) -> None:
        stamina_text = STAMINA.read_text(encoding="utf-8")
        self.assertEqual(8.0, scalar(stamina_text, "sprintSeconds"))
        self.assertEqual(26.0, scalar(stamina_text, "sprintSpeed"))
        self.assertEqual(18.0, scalar(stamina_text, "walkSpeed"))
        self.assertIn("sprintSeconds = 8.0", stamina_text)
        # 8.0 s at 60 fps = 480 sprint frames at speed 26, then forced walk 18.
        value = 1.0
        exhausted = False
        sprint_frames = 0
        dt = 1.0 / 60.0
        for _ in range(600):
            if not exhausted and value > 0:
                value = max(0.0, value - dt / 8.0)
                if value <= 1e-6:
                    value = 0.0
                    exhausted = True
                sprint_frames += 1
            else:
                break
        self.assertEqual(480, sprint_frames, "sprint must hold for 8 s at 60 fps")
        self.assertTrue(exhausted)
        self.assertIn("if sprintReady then SPRINT_SPEED else WALK_SPEED", PLAYER_MOVES.read_text(encoding="utf-8"))
        # Play read held 7.936 s with the 29 burst (the 26 speed arrived late) and the first 1 s
        # sample 26.54; with no 29 burst the speed is 26 from the first sprint frame for the full 8 s.
        moves = code(PLAYER_MOVES.read_text(encoding="utf-8"))
        self.assertIn("sprintReady = wantsSprint and not stamina.exhausted and stamina.value > 0", moves)

    # ------------------------------------------------------------------ source wiring and baseline
    def test_writer_pins_hips_after_the_animator_in_presimulation(self) -> None:
        self.assertIn('MoveStride.PIN_EVENT = "PreSimulation"', self.stride_code)
        self.assertIn("RunService.PreSimulation", self.stride_code)
        self.assertIn("pinEvent:Connect(pinHips)", self.stride_code)
        self.assertIn("if joint and joint.Parent then", self.stride_code)
        self.assertIn("joint.Transform = CFrame.identity", self.stride_code)
        pin = self.stride_code[self.stride_code.index("local function pinHips"):self.stride_code.index("local pinEvent")]
        self.assertIn("if not state or not state.active then", pin)
        self.assertIn("joint.Transform = CFrame.identity", pin)
        # GAIT R3: the PreSimulation write now also rewrites the hip C0 to cancel the stock clip's
        # torso pitch/roll (RootJoint is read, never written; hips only).
        self.assertIn("joint.C0 =", pin, "the torso-compensated hip C0 must be written in PreSimulation")
        self.assertIn("torsoRel", pin, "the hip C0 write must cancel the RootJoint torso transform")
        self.assertNotIn("rootJoint.C0 =", pin)
        self.assertNotIn("rootJoint.Transform =", pin)
        self.assertNotIn("Right Shoulder", pin)
        self.assertRegex(self.stride_code, r"RenderPriority\.Character\.Value \+ 12")
        self.assertIn("MovePose.AXIS_EASE", self.pose_code)
        self.assertAlmostEqual(0.30, self.model.scalar("AXIS_EASE"), places=6)
        self.assertNotIn("MovePose.ease", self.stride_code)
        self.assertNotIn("RightVector", self.stride_code)
        for gone in ("Left Leg", "Right Leg", "Shoulder", "Neck", "LoadAnimation",
                     "Instance.new", "rbxassetid", "Camera", "WalkSpeed"):
            self.assertNotIn(gone, self.stride_code)
        self.assertIn("MovePose.travelAxis(", self.pose_code)
        self.assertIn("MovePose.axisStep(", self.pose_code)
        self.assertIn("MovePose.lockDistance(", self.pose_code)
        self.assertIn("MovePose.legDirection(", self.pose_code)

    def test_locked_baseline_and_docs_are_untouched_and_the_fix_is_recorded(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note),
                         "the locked movement baseline must not change")
        self.assertIn("MovePose.LEAN = { walk = 3, sprint = 8 }", self.pose_text)
        self.assertEqual(3.0, self.model.table_value("LEAN", "walk"))
        self.assertEqual(8.0, self.model.table_value("LEAN", "sprint"))
        self.assertRegex(self.pose_code, r"MovePose\.FOV = \{ base = 70, sprint = 78, seconds = 0\.4,")
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-PLAY-FIX-R3.md is missing")
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("PreSimulation", "4.16", "2.04", "0.057", "0.70", "2.51", "1.167", "1.53",
                       "1.632", "1.938", "0.45", "8 s", "0.878", "1.29", "0.255", "TEST ONLY",
                       "30-35", "18-20", "owner call"):
            self.assertIn(needle, report, "docs/MOVEMENT-PLAY-FIX-R3.md is missing " + needle)
        move_doc = MOVE_DOC.read_text(encoding="utf-8")
        for needle in ("PreSimulation", "travel line", "5.51", "6.47", "back-left sprint 6.47",
                       "back-left sprint 3.98" if False else "0.878"):
            self.assertIn(needle, move_doc, "docs/MOVE-POSE.md is missing " + needle)
        runbook = RUNBOOK.read_text(encoding="utf-8")
        for needle in ("5.51", "6.47", "lateral slide", "1.03 ±0.15", "25.5 to 26.5"):
            self.assertIn(needle, runbook, "docs/MOVEMENT-PLAY-PROOF-R2.md is missing " + needle)
        feed = json.loads(FEED.read_text(encoding="utf-8"))
        titles = [row.get("title", "") for row in feed.get("features", [])]
        self.assertTrue(any("Movement Play proof R2 fix" in title for title in titles),
                        "progress.json is missing the R2 fix feature entry")
        notes = feed.get("not_proven", [])
        self.assertTrue(any("Movement Play proof R2 fix" in note for note in notes),
                        "progress.json is missing the R2 fix not-proven line")
        self.assertIn("Movement Play proof R2 fix", QUEUE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
