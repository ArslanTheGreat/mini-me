"""FootIK.targetFor sanitizes non-number X, Y and Z fields on a table foot. New in pass 32: pass 31 round 18 replaced a non-table foot and pass 28 round 20 guarded non-finite numbers, not string fields on a table foot; math.abs('bad') errored. (TEST ONLY)."""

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


class MovementPass32Round13Test(unittest.TestCase):
    def test_target_for_sanitizes_table_components(self) -> None:
        f = code(SRC / "client/FootIK.luau")
        start = f.index("function FootIK.targetFor")
        end = f.index("local function rayFilter", start)
        fn = f[start:end]
        guard = "fx, fy, fz = tonumber(fx) or 0, tonumber(fy) or 0, tonumber(fz) or 0"
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local fx, fy, fz = foot.X, foot.Y, foot.Z"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if fx ~= fx or fy ~= fy or fz ~= fz"))

        def target_for(foot, delta):
            fx = foot.get("X")
            fy = foot.get("Y")
            fz = foot.get("Z")
            fx = fx if isinstance(fx, (int, float)) and fx == fx and abs(fx) != math.inf else 0
            fy = fy if isinstance(fy, (int, float)) and fy == fy and abs(fy) != math.inf else 0
            fz = fz if isinstance(fz, (int, float)) and fz == fz and abs(fz) != math.inf else 0
            d = delta if isinstance(delta, (int, float)) and delta == delta and abs(delta) != math.inf else 0
            return fx, fy + d, fz

        self.assertEqual((0.0, 2.3, 3.0), target_for({"X": "bad", "Y": 2, "Z": 3}, 0.3))
        self.assertEqual((1.0, 2.3, 3.0), target_for({"X": 1, "Y": 2, "Z": 3}, 0.3))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootIK.luau").read_bytes(),
            (MAP / "Client/FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
