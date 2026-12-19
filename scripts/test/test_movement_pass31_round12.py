"""Parkour.unit scales huge finite move components by their larger absolute value before the magnitude. New in pass 31: pass 24 round 20 guarded non-number inputs only; a huge finite x or z overflowed x*x and returned a zero direction instead of a unit one. (TEST ONLY)."""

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


class MovementPass31Round12Test(unittest.TestCase):
    def test_unit_scales_before_magnitude(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("local function unit(move)")
        end = p.index("local function clampSpeed", start)
        fn = p[start:end]
        needles = (
            "local scale = math.max(math.abs(x), math.abs(z))",
            "if scale <= 0 then",
            "local ux, uz = x / scale, z / scale",
            "local m = math.sqrt(ux * ux + uz * uz)",
            "return { x = ux / m, z = uz / m }",
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def unit(x, z):
            if x != x or abs(x) == math.inf:
                x = 0.0
            if z != z or abs(z) == math.inf:
                z = 0.0
            scale = max(abs(x), abs(z))
            if scale <= 0:
                return None
            ux, uz = x / scale, z / scale
            m = math.sqrt(ux * ux + uz * uz)
            return (ux / m, uz / m)

        ux, uz = unit(1e308, 1e308)
        self.assertAlmostEqual(0.70710678, ux, places=6)
        self.assertAlmostEqual(0.70710678, uz, places=6)
        self.assertEqual((0.0, -1.0), unit(0, -1))
        self.assertIsNone(unit(0, 0))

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
