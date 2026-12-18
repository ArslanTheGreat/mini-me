"""Movement audit pass 26 round 12: Parkour.step rejects non-finite dt (TEST ONLY).

New in pass 26: the parkour step now sanitizes a non-number, NaN, infinite or negative dt to 0
before the cooldown and move timer decay, so a bad frame cannot turn every timer into NaN.
Pass 19 round 02 sanitized corrupted state fields; the dt input had no guard.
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


class MovementPass26Round12Test(unittest.TestCase):
    def test_step_rejects_nonfinite_dt(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        start = p.index("function Parkour.step")
        end = p.index("local base = if input.sprint", start)
        fn = p[start:end]
        guard = "dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end"
        self.assertIn(guard, fn)
        self.assertNotIn("dt = math.max(dt or 0, 0)", p)

        def step_dt(dt):
            dt = dt if isinstance(dt, (int, float)) else 0.0
            if dt != dt or abs(dt) == math.inf or dt < 0:
                dt = 0.0
            return dt

        self.assertEqual(0.0, step_dt(float("nan")))
        self.assertEqual(0.0, step_dt(math.inf))
        self.assertEqual(0.0, step_dt(-0.5))
        self.assertAlmostEqual(1 / 60, step_dt(1 / 60), places=9)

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
