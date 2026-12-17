"""Movement audit pass 1 round 19: no-backward-sprint checks the flat camera forward.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MOVES = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PlayerMoves.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round19Test(unittest.TestCase):
    def test_sprint_allowed_uses_flat_look_vector(self) -> None:
        code = strip_comments(MOVES.read_text(encoding="utf-8"))
        allowed = code[code.index("local function sprintAllowed"):code.index("local function burstSpeed")]
        self.assertIn("local look = camera.CFrame.LookVector", allowed)
        self.assertIn("local flat = Vector3.new(look.X, 0, look.Z)", allowed)
        self.assertIn("if flat.Magnitude ~= flat.Magnitude or flat.Magnitude < 0.001 then", allowed)
        self.assertIn("local move = hum.MoveDirection; if move.X ~= move.X or move.Z ~= move.Z or math.abs(move.X) == math.huge or math.abs(move.Z) == math.huge then return true end; return move:Dot(flat.Unit) > BACKWARD_DOT", allowed)
        self.assertNotIn("Dot(camera.CFrame.LookVector)", allowed)
        # A steep camera pitch shrinks the old dot: a backward move must still fail the check.
        look = (0.0, 0.985, -0.174)
        backward = (0.0, 0.0, 1.0)
        old_dot = sum(a * b for a, b in zip(look, backward))
        flat_len = (look[0] ** 2 + look[2] ** 2) ** 0.5
        new_dot = (look[0] * backward[0] + look[2] * backward[2]) / flat_len
        self.assertGreater(old_dot, -0.2, "the old pitched dot wrongly allows backward sprint")
        self.assertLess(new_dot, -0.2, "the flat dot refuses backward sprint at any pitch")


if __name__ == "__main__":
    unittest.main()
