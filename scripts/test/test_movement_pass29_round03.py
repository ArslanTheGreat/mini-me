"""MovePose.cadenceFor resets a non-number, NaN or infinite speed to zero before dividing (TEST ONLY). New in pass 29: pass 28 round 14 scaled MovementClips vectors, not MovePose cadence. (TEST ONLY)."""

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


class MovementPass29Round03Test(unittest.TestCase):
    def test_cadence_for_sanitizes_speed(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.cadenceFor")
        end = p.index("function MovePose.gaitPhase", start)
        fn = p[start:end]
        self.assertIn("local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end", fn)
        self.assertIn("if cycle <= 0 then", fn)

        def stride_for(s):
            if s <= 18:
                return 4.08
            if s >= 26:
                return 5.02
            k = (s - 18) / 8.0
            return 4.08 + (5.02 - 4.08) * (k * k * (3 - 2 * k))

        def cadence(speed):
            s = speed if isinstance(speed, (int, float)) and speed == speed and abs(speed) != math.inf else 0.0
            cycle = stride_for(s)
            return 0.0 if cycle <= 0 else s / cycle

        self.assertEqual(0.0, cadence(float("nan")))
        self.assertEqual(0.0, cadence(math.inf))
        self.assertEqual(0.0, cadence("bad"))
        self.assertAlmostEqual(18.0 / 4.08, cadence(18.0), places=9)
        self.assertAlmostEqual(26.0 / 5.02, cadence(26.0), places=9)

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
