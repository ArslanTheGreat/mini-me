"""Movement audit pass 1 round 16: sprint FOV resets when the local character changes.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MovePoseRunner.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round16Test(unittest.TestCase):
    def test_fov_resets_for_a_new_local_character(self) -> None:
        code = strip_comments(RUNNER.read_text(encoding="utf-8"))
        self.assertIn("MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovCharacter = nil", code)
        fov = code[code.index("function MovePoseRunner.easeFov"):code.index("local function publish")]
        self.assertIn("MovePoseRunner.fovCharacter ~= character", fov)
        self.assertIn("MovePoseRunner.fov = MovePose.FOV.base", fov)
        self.assertIn("MovePoseRunner.fovCharacter = character", fov)
        self.assertIn("MovePoseRunner.fov = MovePose.ease(MovePoseRunner.fov, target, dt or 1 / 60, MovePose.FOV.seconds)", fov)


if __name__ == "__main__":
    unittest.main()
