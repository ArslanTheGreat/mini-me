"""Movement audit pass 1 round 3: zero flat movement never builds a zero-vector Unit.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MovePoseRunner.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round03Test(unittest.TestCase):
    def test_move_fallback_guards_zero_flat_vector(self) -> None:
        code = strip_comments(RUNNER.read_text(encoding="utf-8"))
        tick = code[code.index("function MovePoseRunner.tick"):code.index("MovePoseRunner.stepLiftTarget")]
        self.assertIn("local unit = if flat.Magnitude > 0.001 then flat.Unit else Vector3.zero", tick)
        self.assertNotIn("local unit = flat.Unit", tick)


if __name__ == "__main__":
    unittest.main()
