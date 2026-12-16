"""Movement audit pass 1 round 4: a teleport clears stale speed and lean.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MovePoseRunner.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round04Test(unittest.TestCase):
    def test_teleport_resets_speed_and_lean_state(self) -> None:
        code = strip_comments(RUNNER.read_text(encoding="utf-8"))
        tick = code[code.index("function MovePoseRunner.tick"):code.index("MovePoseRunner.stepLiftTarget")]
        self.assertIn("raw = 0; runner.speedRaw = 0; runner.stateSpeed = 0; runner.leanDeg = 0; runner.state.leanSpeed = 0; runner.state.outLean = 0", tick)


if __name__ == "__main__":
    unittest.main()
