"""Movement audit pass 26 round 18: MovePoseRunner.stepLiftTarget rejects non-finite move input (TEST ONLY).

New in pass 26: the step-lift probe now sanitizes a non-number, NaN or infinite move X or Z to
0 and returns 0 when the flat length is not finite, so a bad move vector cannot feed NaN into
the ahead ray origin. Pass 22 round 08 normalized huge finite move vectors; NaN was open.
The edits are same-line replacements; the file stays 735 lines with pins 193/194 and 535/536.
"""

from __future__ import annotations

import math
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass26Round18Test(unittest.TestCase):
    def test_step_lift_target_rejects_nonfinite_move(self) -> None:
        raw = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8")
        lines = raw.splitlines()
        self.assertEqual(735, len(lines))
        r = code(SRC / "client" / "MovePoseRunner.luau")
        start = r.index("function MovePoseRunner.stepLiftTarget")
        end = r.index("function MovePoseRunner.publishFeel", start)
        fn = r[start:end]
        self.assertIn("local x = tonumber(moveX) or 0; if x ~= x or math.abs(x) == math.huge then x = 0 end", fn)
        self.assertIn("local z = tonumber(moveZ) or 0; if z ~= z or math.abs(z) == math.huge then z = 0 end", fn)
        self.assertIn("if len < 0.0001 or len ~= len or math.abs(len) == math.huge then", fn)
        self.assertLess(fn.index("tonumber(moveX)"), fn.index("local unit = Vector3.new"))

        def step_lift(move_x, move_z):
            x = move_x if isinstance(move_x, (int, float)) else 0.0
            z = move_z if isinstance(move_z, (int, float)) else 0.0
            if x != x or abs(x) == math.inf:
                x = 0.0
            if z != z or abs(z) == math.inf:
                z = 0.0
            length = math.sqrt(x * x + z * z)
            if length < 0.0001 or length != length or abs(length) == math.inf:
                return 0.0
            return 0.18

        self.assertEqual(0.18, step_lift(float("nan"), 1.0))
        self.assertEqual(0.0, step_lift(float("nan"), float("nan")))
        self.assertEqual(0.0, step_lift(math.inf, 0.0))
        self.assertEqual(0.18, step_lift(0.0, -1.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "MovePoseRunner.luau").read_bytes(),
            (MAP / "Client" / "MovePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
