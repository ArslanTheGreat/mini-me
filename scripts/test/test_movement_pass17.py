"""Movement audit pass 17 (repo side, R6, TEST ONLY): 20-round audit guards.

Fresh faults audited in the movement lane after passes 1 to 16: HL/LM MovePose parity,
non-finite pose and clip inputs, pause and FOV published state, WalkSpeed and step-lift
guards, MoveClip helper guards, PlayerMoves probes and double jump guards, SprintWind
direction guards, MoveFeel shoulder pitch guards, StancePoseRunner HipHeight guards and
FootDust non-finite speed guards. Gait values, the 8231eeb9 gait fix, sprint lean,
BACKWARD_DOT and Studio work stay untouched.
"""

from __future__ import annotations

import json
import math
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
POSE = SRC / "shared" / "MovePose.luau"
CLIP = SRC / "shared" / "MoveClip.luau"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
PLAYER_MOVES = SRC / "client" / "PlayerMoves.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
WIND = SRC / "client" / "SprintWind.luau"
FEEL = SRC / "client" / "MoveFeel.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"
FOOTDUST = SRC / "client" / "FootDust.luau"
MAP_POSE = ROOT / "projects" / "hidden-gems" / "Shared" / "MovePose.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS17.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
PASS16_REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS16.md"
PRIORS = [ROOT / "docs" / f"MOVEMENT-AUDIT-PASS{index}.md" for index in list(range(1, 15)) + [16]]
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def finite(value) -> bool:
    return isinstance(value, (int, float)) and value == value and abs(value) != math.inf


class MovementPass17Test(unittest.TestCase):
    def setUp(self) -> None:
        self.pose_text = POSE.read_text(encoding="utf-8")
        self.pose_code = code(self.pose_text)
        self.pose_lines = self.pose_code.splitlines()
        self.clip_text = CLIP.read_text(encoding="utf-8")
        self.clip_code = code(self.clip_text)
        self.runner_text = RUNNER.read_text(encoding="utf-8")
        self.runner_code = code(self.runner_text)
        self.runner_lines = self.runner_text.splitlines()
        self.stride_text = STRIDE.read_text(encoding="utf-8")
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
        self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", PASS16_REPORT.read_text(encoding="utf-8"), re.M)))
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", self.runner_lines[193].strip())
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS17.md is missing")
        self.assertIn("TEST ONLY", self.report())

    # ------------------------------------------------------------------ round 02
    def test_round02_movepose_map_copy_parity(self) -> None:
        self.assertEqual(self.pose_text.replace("\r\n", "\n"), MAP_POSE.read_text(encoding="utf-8").replace("\r\n", "\n"))
        # The map copy missed the pass 16 NaN guards, so HL/LM parity failed.
        self.assertIn("if not dt or dt ~= dt or dt <= 0 then", code(MAP_POSE.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
