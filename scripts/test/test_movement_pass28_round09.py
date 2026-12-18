"""Parkour.canClimb refuses a missing, non-table or zero wall normal (TEST ONLY). New in pass 28: canClimb validates wall.normal length before wallTilt, whose pass 22 contract still returns 0 for a zero normal; a zero normal previously passed the climb tilt check."""

from __future__ import annotations

import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass28Round09Test(unittest.TestCase):
    def test_can_climb_refuses_degenerate_wall_normal(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        start = p.index("function Parkour.canClimb")
        end = p.index("function Parkour.canVault", start)
        fn = p[start:end]
        for needle in (
            "local n = wall.normal",
            'if type(n) ~= "table" then return false end',
            "local nx, ny, nz = tonumber(n.x) or 0, tonumber(n.y) or 0, tonumber(n.z) or 0",
            "if nx ~= nx or ny ~= ny or nz ~= nz or math.abs(nx) == math.huge or math.abs(ny) == math.huge or math.abs(nz) == math.huge then return false end",
            "if nx * nx + ny * ny + nz * nz < 1e-12 then return false end",
        ):
            self.assertIn(needle, fn)
        self.assertLess(fn.index("nx * nx + ny * ny + nz * nz < 1e-12"), fn.index("Parkour.wallTilt(wall)"))

        def can_climb(wall):
            if not isinstance(wall, dict):
                return False
            d = wall.get("distance")
            if not isinstance(d, (int, float)) or d != d or abs(d) == math.inf or d < 0 or d > 3.0:
                return False
            n = wall.get("normal")
            if not isinstance(n, dict):
                return False
            nx = n.get("x") if isinstance(n.get("x"), (int, float)) else 0
            ny = n.get("y") if isinstance(n.get("y"), (int, float)) else 0
            nz = n.get("z") if isinstance(n.get("z"), (int, float)) else 0
            if any(v != v or abs(v) == math.inf for v in (nx, ny, nz)) or nx * nx + ny * ny + nz * nz < 1e-12:
                return False
            top = wall.get("top")
            if not isinstance(top, (int, float)) or top != top or top <= 0 or top > 8.0:
                return False
            return True

        self.assertFalse(can_climb({"distance": 1.5, "top": 4.0, "normal": None}))
        self.assertFalse(can_climb({"distance": 1.5, "top": 4.0}))
        self.assertFalse(can_climb({"distance": 1.5, "top": 4.0, "normal": {"x": 0, "y": 0, "z": 0}}))
        self.assertTrue(can_climb({"distance": 1.5, "top": 4.0, "normal": {"x": 1, "y": 0, "z": 0}}))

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
