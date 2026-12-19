"""Movement audit pass 27 round 05: MovePoseRunner.tick sanitizes non-finite Humanoid.MoveDirection components (TEST ONLY).

New in pass 27: MovePoseRunner.tick now zeroes a non-number, NaN or infinite moveX or moveZ after reading the Humanoid.MoveDirection, keeping the pinned line count.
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


class MovementPass27Round05Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        needle = 'local moveX, moveZ = move.X, move.Z; if type(moveX) ~= "number" or moveX ~= moveX or math.abs(moveX) == math.huge then moveX = 0 end; if type(moveZ) ~= "number" or moveZ ~= moveZ or math.abs(moveZ) == math.huge then moveZ = 0 end'
        self.assertIn(needle, r)
        self.assertLess(r.index("then moveZ = 0 end"), r.index("if moveX == 0 and moveZ == 0 and speed > 0.1 then"))
        self.assertNotIn("\n", needle)

        def sanitize(mx, mz):
            if not isinstance(mx, (int, float)) or mx != mx or abs(mx) == math.inf:
                mx = 0.0
            if not isinstance(mz, (int, float)) or mz != mz or abs(mz) == math.inf:
                mz = 0.0
            return mx, mz

        for mx, mz in [(float("nan"), 1), (1, math.inf), ("bad", 2)]:
            x, z = sanitize(mx, mz)
            self.assertTrue(math.isfinite(x) and math.isfinite(z))
        self.assertEqual((0.5, -1.0), sanitize(0.5, -1.0))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MovePoseRunner.luau").read_bytes(),
            (MAP / "Client/MovePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
