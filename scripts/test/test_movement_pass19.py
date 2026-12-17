"""Movement audit pass 19 (repo side, R6, TEST ONLY): 20-round all-movement guards.

Fresh faults audited in the movement lane after pass 18: Parkour.clear and step state
sanitizing, climb grounded gate, slide jump cooldown, roll fall speed, wall-run guard,
PlayerMoves slide/roll/dash/wall-run/boost wiring, Locomotion parkour labels, isGrounded
non-ground states, pause pose reset, turn non-finite inputs, MovePose.leanFor infinity,
stance step-aside, Landing non-finite speed/health, walkReverse track speed and vault arc
sanitizing. No Studio work, no save, no publish: every round stays TEST ONLY.
"""

from __future__ import annotations

import math
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
PARKOUR = SRC / "shared" / "Parkour.luau"
MAP_PARKOUR = MAP / "Shared" / "Parkour.luau"
MOVES = SRC / "client" / "PlayerMoves.luau"
MAP_MOVES = MAP / "Client" / "PlayerMoves.luau"
LOCO = SRC / "client" / "Locomotion.luau"
MAP_LOCO = MAP / "Client" / "Locomotion.luau"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
MAP_RUNNER = MAP / "Client" / "MovePoseRunner.luau"
POSE = SRC / "shared" / "MovePose.luau"
MAP_POSE = MAP / "Shared" / "MovePose.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"
MAP_STANCE = MAP / "Client" / "StancePoseRunner.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
MAP_STRIDE = MAP / "Client" / "MoveStride.luau"
LANDING = SRC / "shared" / "Landing.luau"
MAP_LANDING = MAP / "Shared" / "Landing.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS19.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
BOARD = ROOT / "BOARD-BUFFY.md"
HANDOFF = ROOT / "docs" / "BUCK-HANDOFF.md"
WHERE = ROOT / "docs" / "WHERE-WE-ARE.md"
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass19Test(unittest.TestCase):
    def setUp(self) -> None:
        self.parkour = PARKOUR.read_text(encoding="utf-8")
        self.moves = MOVES.read_text(encoding="utf-8")
        self.loco = LOCO.read_text(encoding="utf-8")
        self.runner = RUNNER.read_text(encoding="utf-8")
        self.runner_lines = self.runner.splitlines()
        self.pose = POSE.read_text(encoding="utf-8")
        self.stance = STANCE.read_text(encoding="utf-8")
        self.stride = STRIDE.read_text(encoding="utf-8")
        self.landing = LANDING.read_text(encoding="utf-8")

    def baseline_ok(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    def same_map_copy(self, beta: Path, map_path: Path) -> None:
        self.assertEqual(beta.read_text(encoding="utf-8").replace("\r\n", "\n"),
                         map_path.read_text(encoding="utf-8").replace("\r\n", "\n"),
                         f"{map_path.name} map copy is stale")

    def report(self) -> str:
        return REPORT.read_text(encoding="utf-8")


    def test_round01_parkour_clear_resets_all_move_state(self) -> None:
        p = self.parkour
        for needle in ("state.uses = Parkour.CFG.dash.uses", "state.energy = 1", "state.wasGrounded = true", "state.dir = { x = 0, z = -1 }", "state.boosting = false"):
            self.assertIn(needle, p)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)
        self.baseline_ok()
