"""MovePose.step resets a non-string or unknown stored state.direction to forward before publishing. New in pass 32: pass 8 and pass 9 checked the heading row assignment and angle lookup, not a corrupted stored direction; outDirection and the angles read an invalid key. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"

ROWS = ("forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight")


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round04Test(unittest.TestCase):
    def test_step_resets_corrupted_direction(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.step")
        end = p.index("function MovePose.easeHeadingYaw", start)
        fn = p[start:end]
        guard = 'if type(state.direction) ~= "string" or not MovePose.ANGLES[state.direction] then state.direction = "forward" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local angles = MovePose.ANGLES[state.direction]"))

        def clean(value):
            return value if isinstance(value, str) and value in ROWS else "forward"

        self.assertEqual("forward", clean("sideways"))
        self.assertEqual("forward", clean(7))
        self.assertEqual("forward", clean({"name": "left"}))
        self.assertEqual("left", clean("left"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MovePose.luau").read_bytes(),
            (MAP / "Shared/MovePose.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
