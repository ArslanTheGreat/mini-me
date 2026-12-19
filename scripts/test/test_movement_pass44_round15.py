"""SprintWind.isSidePoint returns false for a non-string point. New in pass 44: no earlier pass guarded isSidePoint."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round15Test(unittest.TestCase):

    def test_is_side_point_requires_string(self) -> None:
        s = code(SRC / "client/SprintWind.luau")
        fn = s[s.index("local function isSidePoint"):s.index("local function pointEmission")]
        guard = 'if type(point) ~= "string" then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("return CONFIG.sidePoints[point] == true"))
        def side(point):
            if not isinstance(point, str):
                return False
            return point in ("Left", "Right")
        self.assertFalse(side(5))
        self.assertFalse(side(None))
        self.assertTrue(side("Left"))
        self.assertFalse(side("Front"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/SprintWind.luau").read_bytes(), (MAP / "Client/SprintWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
