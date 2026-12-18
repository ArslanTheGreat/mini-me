"""Movement audit pass 26 round 11: Parkour.wallTilt rejects non-finite normal components (TEST ONLY).

New in pass 26: a wall normal with a NaN or infinite component now reads 90 degrees of tilt, so
canClimb refuses the wall. Before, the NaN length made the tilt NaN and the climb comparison
passed. Pass 22 round 09 covered huge finite normal scaling, not non-finite components.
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


class MovementPass26Round11Test(unittest.TestCase):
    def test_wall_tilt_rejects_nonfinite_normal(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        start = p.index("function Parkour.wallTilt")
        end = p.index("function Parkour.canClimb", start)
        fn = p[start:end]
        guard = "if nx ~= nx or ny ~= ny or nz ~= nz or math.abs(nx) == math.huge or math.abs(ny) == math.huge or math.abs(nz) == math.huge then"
        self.assertIn(guard, fn)
        self.assertIn("return 90", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("local len = math.sqrt"))

        def tilt(nx, ny, nz):
            if any(not isinstance(v, (int, float)) or v != v or abs(v) == math.inf for v in (nx, ny, nz)):
                return 90.0
            length = math.sqrt(nx * nx + ny * ny + nz * nz)
            if length < 1e-6:
                return 0.0
            return math.degrees(math.asin(max(0.0, min(1.0, abs(ny) / length))))

        self.assertEqual(90.0, tilt(float("nan"), 0.0, 0.0))
        self.assertEqual(90.0, tilt(0.0, math.inf, 0.0))
        self.assertEqual(90.0, tilt(0.0, 0.0, -math.inf))
        self.assertGreater(tilt(float("nan"), 0.0, 0.0), 10.0)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared" / "Parkour.luau").read_bytes(),
            (MAP / "Shared" / "Parkour.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
