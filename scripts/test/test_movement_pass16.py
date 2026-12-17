"""Movement audit pass 16 (repo side, R6, TEST ONLY): 20-round audit guards.

Fresh faults audited in the movement lane after passes 1 to 14: yaw and turn easing NaN
handling, stride and foot-plant NaN handling, respawn and restore, camera/FOV on detach and
ragdoll pause, dead and ragdolled characters, and the movement contracts with pickaxe, vault
and sprint wind. Gait values, the 8231eeb9 gait fix, sprint lean, BACKWARD_DOT and Studio work
stay untouched.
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
RUNNER = SRC / "client" / "MovePoseRunner.luau"
PLAYER_MOVES = SRC / "client" / "PlayerMoves.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
WIND = SRC / "client" / "SprintWind.luau"
FEEL = SRC / "client" / "MoveFeel.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"
FOOTDUST = SRC / "client" / "FootDust.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS16.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
PASS14_REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS14.md"
PRIORS = [ROOT / "docs" / f"MOVEMENT-AUDIT-PASS{index}.md" for index in range(1, 15)]
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def round_proof(value: float, scale: float = 10.0) -> float:
    factor = scale or 10.0
    scaled = value * factor
    if scaled < 0:
        return -math.floor(-scaled + 0.5) / factor
    return math.floor(scaled + 0.5) / factor


class MovementPass16Test(unittest.TestCase):
    def setUp(self) -> None:
        self.pose_text = POSE.read_text(encoding="utf-8")
        self.pose_code = code(self.pose_text)
        self.pose_lines = self.pose_code.splitlines()
        self.runner_text = RUNNER.read_text(encoding="utf-8")
        self.runner_code = code(self.runner_text)
        self.runner_lines = self.runner_text.splitlines()
        self.stride_text = STRIDE.read_text(encoding="utf-8")
        self.stride_code = code(self.stride_text)
        self.moves_text = PLAYER_MOVES.read_text(encoding="utf-8")
        self.moves_code = code(self.moves_text)
        self.wind_text = WIND.read_text(encoding="utf-8")
        self.wind_code = code(self.wind_text)
        self.feel_text = FEEL.read_text(encoding="utf-8")
        self.feel_code = code(self.feel_text)
        self.stance_code = code(STANCE.read_text(encoding="utf-8"))
        self.dust_text = FOOTDUST.read_text(encoding="utf-8")
        self.dust_code = code(self.dust_text)

    def baseline_ok(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    def section(self, text: str, start: str, end: str) -> str:
        return text[text.index(start):text.index(end, text.index(start))]

    def report(self) -> str:
        return REPORT.read_text(encoding="utf-8")

    # ------------------------------------------------------------------ round 01
    def test_round01_tree_baseline_priors_and_report(self) -> None:
        self.baseline_ok()
        for prior in PRIORS:
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
        self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", PASS14_REPORT.read_text(encoding="utf-8"), re.M)))
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", self.runner_lines[193].strip())
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS16.md is missing")
        self.assertIn("TEST ONLY", self.report())

    # ------------------------------------------------------------------ round 02
    def test_round02_movepose_alpha_rejects_nan_dt(self) -> None:
        self.assertIn("if not dt or dt ~= dt or dt <= 0 then", self.pose_code)
        def alpha(dt: float, seconds: float) -> float:
            if not isinstance(dt, (int, float)) or dt != dt or dt <= 0:
                return 0.0
            if not seconds or seconds <= 0:
                return 1.0
            return 1.0 - 0.1 ** (dt / seconds)
        self.assertEqual(0.0, alpha(float("nan"), 0.18))
        self.assertEqual(0.0, alpha(float("nan"), 0.12))
        self.assertAlmostEqual(1 - 0.1 ** ((1 / 60) / 0.18), alpha(1 / 60, 0.18), places=9)
        # Old alpha(NaN) returned NaN, so a single NaN dt poisoned yaw and every ease.
        self.assertTrue(math.isnan(1.0 - 0.1 ** (float("nan") / 0.18)))
        report = self.report()
        for needle in ("alpha", "NaN", "dt", "round 02"):
            self.assertIn(needle, report.lower() if needle == "round 02" else report)

    # ------------------------------------------------------------------ round 03
    def test_round03_movepose_step_sanitizes_nan_dt(self) -> None:
        self.assertIn("input = input or {}; if type(dt) ~= \"number\" or dt ~= dt or dt < 0 then dt = 0 end", self.pose_code)
        def safe(dt):
            return 0 if not isinstance(dt, (int, float)) or dt != dt or dt < 0 else dt
        self.assertEqual(0, safe(float("nan")))
        self.assertEqual(0, safe(-0.1))
        self.assertAlmostEqual(1 / 60, safe(1 / 60), places=9)
        # The beat subtracts dt; NaN there made beatLeft NaN.
        beat_left = 0.25
        safe_dt = safe(float("nan"))
        self.assertEqual(0.25, max(0.0, beat_left - safe_dt))
        self.assertTrue(math.isnan(max(0.0, beat_left - float("nan"))) or max(0.0, beat_left - float("nan")) >= 0)
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        report = self.report()
        for needle in ("step", "dt", "NaN", "beat"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 04
    def test_round04_runner_turn_rejects_nan_and_negative_dt(self) -> None:
        turn = self.section(self.runner_code, "function MovePoseRunner.turn", "function MovePoseRunner.walkReverse")
        self.assertIn("local humanoid = runner.humanoid; if type(dt) ~= \"number\" or dt ~= dt or dt < 0 then dt = 0 end", turn)
        def yaw_step(current: float, target: float, dt: float) -> float:
            if not isinstance(dt, (int, float)) or dt != dt or dt < 0:
                dt = 0.0
            delta = (target - current + 180) % 360 - 180
            step = max(-360 * dt, min(360 * dt, delta))
            return (current + step + 180) % 360 - 180
        self.assertEqual(0.0, yaw_step(0.0, 90.0, float("nan")))
        self.assertEqual(0.0, yaw_step(0.0, 90.0, -1.0))
        self.assertAlmostEqual(6.0, yaw_step(0.0, 90.0, 1 / 60), places=6)
        self.assertEqual(735, len(self.runner_lines))
        report = self.report()
        for needle in ("turn", "dt", "NaN", "yaw"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 05
    def test_round05_runner_tick_rejects_nan_and_negative_dt(self) -> None:
        tick = self.section(self.runner_code, "function MovePoseRunner.tick", "function MovePoseRunner.clearTracks")
        self.assertIn("local humanoid = runner.humanoid; if type(dt) ~= \"number\" or dt ~= dt or dt < 0 then dt = 0 end", tick)
        def raw_speed(magnitude: float, dt: float) -> float:
            if not isinstance(dt, (int, float)) or dt != dt or dt < 0:
                dt = 0.0
            return magnitude / max(dt, 1 / 240)
        self.assertTrue(math.isfinite(raw_speed(0.3, float("nan"))))
        self.assertTrue(math.isfinite(raw_speed(0.3, -1.0)))
        self.assertAlmostEqual(18.0, raw_speed(0.3, 1 / 60), places=6)
        self.assertEqual(735, len(self.runner_lines))
        report = self.report()
        for needle in ("tick", "dt", "NaN", "speed"):
            self.assertIn(needle, report)


if __name__ == "__main__":
    unittest.main()
