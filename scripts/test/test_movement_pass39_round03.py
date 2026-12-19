"""MoveClip.directionFor accepts a numeric-string angle before the nearest heading. New in pass 39: pass 25 guarded the non-number check, not a numeric string that became forward. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round03Test(unittest.TestCase):

    def test_direction_for_accepts_numeric_string_angle(self) -> None:
        s = code(SRC / "shared/MoveClip.luau")
        fn = s[s.index("function MoveClip.directionFor"):s.index("MoveClip.UPGRADE_PROOF")]
        guard = 'if type(angleDegrees) == "string" then angleDegrees = tonumber(angleDegrees) or 0 end'
        old = 'if type(angleDegrees) ~= "number" or angleDegrees ~= angleDegrees or math.abs(angleDegrees) == math.huge then angleDegrees = 0 end'
        self.assertIn(guard, fn)
        self.assertIn(old, fn)
        self.assertLess(fn.index(guard), fn.index(old))
        self.assertLess(fn.index(old), fn.index("math.floor(angleDegrees / 45 + 0.5)"))
        names = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]
        def direction_for(a):
            if isinstance(a, str):
                try:
                    a = float(a)
                except ValueError:
                    a = 0.0
            if not isinstance(a, (int, float)) or a != a or abs(a) == float("inf"):
                a = 0.0
            return names[int((a / 45 + 0.5) // 1) % 8]
        self.assertEqual("left", direction_for("90"))
        self.assertEqual("right", direction_for("-90"))
        self.assertEqual("forward", direction_for("bad"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MoveClip.luau").read_bytes(), (MAP / "Shared/MoveClip.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
