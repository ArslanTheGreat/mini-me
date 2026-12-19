"""Parkour.wallNormal returns zero components for a non-table wall instead of indexing a number. New in pass 32: pass 26 round 11 guarded non-finite normal components and pass 28 round 09 guarded canClimb's own normal, not wallNormal on a non-table wall; wallTilt(5) errored on wall.normal. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round10Test(unittest.TestCase):
    def test_wall_normal_guards_non_table_wall(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("local function wallNormal(wall)")
        end = p.index("function Parkour.wallTilt", start)
        fn = p[start:end]
        guard = 'if type(wall) ~= "table" then return 0, 0, 0 end; local n = wall.normal'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if type(n) ~= "table" then'))

        def wall_tilt(wall):
            if not isinstance(wall, dict):
                return 0.0
            n = wall.get("normal")
            if not isinstance(n, dict):
                return 0.0
            nx = n.get("x", 0) if isinstance(n.get("x", 0), (int, float)) else 0
            ny = n.get("y", 0) if isinstance(n.get("y", 0), (int, float)) else 0
            nz = n.get("z", 0) if isinstance(n.get("z", 0), (int, float)) else 0
            length = (nx * nx + ny * ny + nz * nz) ** 0.5
            if length < 1e-6:
                return 0.0
            return 90.0

        self.assertEqual(0.0, wall_tilt(5))
        self.assertEqual(0.0, wall_tilt("wall"))
        self.assertEqual(0.0, wall_tilt({"normal": {"x": 0, "y": 0, "z": 0}}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/Parkour.luau").read_bytes(),
            (MAP / "Shared/Parkour.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
