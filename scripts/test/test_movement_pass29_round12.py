"""MoveStride.frame treats an infinite dt as a bad frame time and uses 1/60 (TEST ONLY). New in pass 29: pass 27 round 08 guarded infinite flat look and pass 28 round 04 recaptured rig parts, not infinite dt. (TEST ONLY)."""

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


class MovementPass29Round12Test(unittest.TestCase):
    def test_frame_rejects_infinite_dt(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        start = s.index("local function frame(dt)")
        end = s.index("local function pinHips", start)
        fn = s[start:end]
        self.assertIn('if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 1 / 60 end', fn)

        def step_dt(dt):
            if not isinstance(dt, (int, float)) or dt != dt or dt < 0 or abs(dt) == math.inf:
                return 1 / 60
            return max(dt, 1 / 240)

        def speed(delta, dt):
            return delta / step_dt(dt)

        self.assertEqual(18.0, speed(0.3, math.inf))
        self.assertEqual(18.0, speed(0.3, float("nan")))
        self.assertAlmostEqual(6.0, speed(0.3, 0.05), places=9)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveStride.luau").read_bytes(),
            (MAP / "Client/MoveStride.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
