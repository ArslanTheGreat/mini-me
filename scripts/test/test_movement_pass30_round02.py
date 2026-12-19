"""MovePose.travelAxis scales by the larger component before the magnitude, so a huge finite along or lateral value still returns a unit axis. New in pass 30: pass 16 guarded finite axes only and pass 29 guarded shortest, turnToward, cadenceFor and gaitPhase, not the overflow of f*f + r*r. (TEST ONLY)."""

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


class MovementPass30Round02Test(unittest.TestCase):
    def test_travel_axis_normalizes_huge_finite_inputs(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.travelAxis")
        end = p.index("function MovePose.axisStep", start)
        fn = p[start:end]
        needles = (
            'local scale = math.max(math.abs(f), math.abs(r))',
            'local mag = math.sqrt((f / scale) * (f / scale) + (r / scale) * (r / scale))',
            'return r / scale / mag, f / scale / mag',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def travel_axis(along, lateral):
            f = along if isinstance(along, (int, float)) and along == along and abs(along) != math.inf else 0.0
            r = lateral if isinstance(lateral, (int, float)) and lateral == lateral and abs(lateral) != math.inf else 0.0
            if f < 0:
                f, r = -f, -r
            scale = max(abs(f), abs(r))
            if scale <= 1e-6:
                return 0.0, 1.0
            mag = math.sqrt((f / scale) ** 2 + (r / scale) ** 2)
            return r / scale / mag, f / scale / mag

        self.assertAlmostEqual(0.0, travel_axis(1e308, 0.0)[0], places=6)
        self.assertAlmostEqual(1.0, travel_axis(1e308, 0.0)[1], places=6)
        self.assertAlmostEqual(-0.8, travel_axis(-3.0, 4.0)[0], places=6)
        self.assertAlmostEqual(0.6, travel_axis(-3.0, 4.0)[1], places=6)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MovePose.luau").read_bytes(),
            (MAP / "Shared/MovePose.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
