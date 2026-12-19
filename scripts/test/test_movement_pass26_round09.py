"""Movement audit pass 26 round 09: SprintWind.movementDirection rejects non-finite velocity and look (TEST ONLY).

New in pass 26: the wind host heading helper now sanitizes a non-finite or huge-finite velocity
or LookVector component before the magnitude test and Unit call, so the host CFrame stays
finite and the streak direction falls back to forward. Pass 18 round 14 guarded the timer
attributes and pass 25 round 15 guarded removal; the heading read had no guard.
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


class MovementPass26Round09Test(unittest.TestCase):
    def test_movement_direction_sanitizes_nonfinite_inputs(self) -> None:
        s = code(SRC / "client" / "SprintWind.luau")
        start = s.index("local function movementDirection(root)")
        end = s.index("local function follow()", start)
        fn = s[start:end]
        self.assertIn("if vx ~= vx or vz ~= vz or math.abs(vx) == math.huge or math.abs(vz) == math.huge then vx, vz = 0, 0 end", fn)
        self.assertIn("if flatMag > 0.5 and flatMag < math.huge then", fn)
        self.assertIn("if lx ~= lx or lz ~= lz or math.abs(lx) == math.huge or math.abs(lz) == math.huge then lx, lz = 0, 0 end", fn)
        self.assertIn("if lookMag > 0.001 and lookMag < math.huge then", fn)
        self.assertIn("return Vector3.new(0, 0, -1)", fn)

        def direction(vx, vz, lx, lz):
            def finite(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not (finite(vx) and finite(vz)):
                vx, vz = 0.0, 0.0
            mag = math.hypot(vx, vz)
            if 0.5 < mag < math.inf:
                return (vx / mag, vz / mag)
            if not (finite(lx) and finite(lz)):
                lx, lz = 0.0, 0.0
            lmag = math.hypot(lx, lz)
            if 0.001 < lmag < math.inf:
                return (lx / lmag, lz / lmag)
            return (0.0, -1.0)

        self.assertEqual((0.0, -1.0), direction(float("nan"), 0.0, float("nan"), 0.0))
        self.assertEqual((0.0, -1.0), direction(math.inf, 0.0, 0.0, 0.0))
        self.assertEqual((1.0, 0.0), direction(10.0, 0.0, 0.0, -1.0))
        self.assertEqual((0.0, 1.0), direction(0.0, 0.0, 0.0, 5.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "SprintWind.luau").read_bytes(),
            (MAP / "Client" / "SprintWind.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
