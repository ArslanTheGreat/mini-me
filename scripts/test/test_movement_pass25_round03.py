"""Movement audit pass 25 round 03: MoveClip.directionFor rejects non-finite angles (TEST ONLY).

New in pass 25: a NaN or infinite stick angle now reads the forward heading row instead of
indexing DIRECTION_ORDER with nil or raising on arithmetic.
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


ORDER = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]


class MovementPass25Round03Test(unittest.TestCase):
    def test_direction_for_rejects_nonfinite_angle(self) -> None:
        m = code(SRC / "shared" / "MoveClip.luau")
        start = m.index("function MoveClip.directionFor")
        end = m.index("return MoveClip.DIRECTION_ORDER[index]", start) + len("return MoveClip.DIRECTION_ORDER[index]")
        fn = m[start:end]
        guard = 'if type(angleDegrees) ~= "number" or angleDegrees ~= angleDegrees or math.abs(angleDegrees) == math.huge then angleDegrees = 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("math.floor(angleDegrees / 45 + 0.5)"))

        def direction_for(angle):
            if not isinstance(angle, (int, float)) or angle != angle or abs(angle) == math.inf:
                angle = 0
            index = (math.floor(angle / 45 + 0.5) % 8) + 1
            return ORDER[index - 1]

        self.assertEqual("forward", direction_for(float("nan")))
        self.assertEqual("forward", direction_for(math.inf))
        self.assertEqual("forward", direction_for("bad"))
        self.assertEqual("forward", direction_for(0))
        self.assertEqual("left", direction_for(90))
        self.assertEqual("right", direction_for(-90))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared" / "MoveClip.luau").read_bytes(),
            (MAP / "Shared" / "MoveClip.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
