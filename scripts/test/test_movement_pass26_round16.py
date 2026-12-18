"""Movement audit pass 26 round 16: FootDust.showCrater rejects non-finite position and normal (TEST ONLY).

New in pass 26: the crater placement now refuses a landing position or surface normal with a
NaN or infinite component before the slot CFrame and chunk throw, so no crater is placed with
NaN geometry. Pass 23 round 09 normalized a huge finite normal; non-finite components were open.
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


class MovementPass26Round16Test(unittest.TestCase):
    def test_show_crater_rejects_nonfinite_position_and_normal(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        start = d.index("local function showCrater")
        end = d.index("craterAt = craterAt % CRATER.slots + 1", start)
        fn = d[start:end]
        self.assertIn("local px, py, pz = position.X, position.Y, position.Z", fn)
        self.assertIn("local nx, ny, nz = normal.X, normal.Y, normal.Z", fn)
        for name in ("px", "py", "pz", "nx", "ny", "nz"):
            self.assertIn(f"{name} ~= {name}", fn)
            self.assertIn(f"math.abs({name}) == math.huge", fn)
        self.assertIn("return false", fn)
        self.assertLess(fn.index("local px, py, pz"), fn.index("if fallHeight < CRATER.minFall"))

        def finite_vec(v):
            return all(isinstance(c, (int, float)) and c == c and abs(c) != math.inf for c in v)

        self.assertFalse(finite_vec((float("nan"), 0.0, 0.0)))
        self.assertFalse(finite_vec((0.0, 0.0, math.inf)))
        self.assertTrue(finite_vec((1.0, 2.0, -3.0)))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "FootDust.luau").read_bytes(),
            (MAP / "Client" / "FootDust.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
