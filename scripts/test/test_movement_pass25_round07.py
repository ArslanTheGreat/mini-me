"""Movement audit pass 25 round 07: MoveFeel.clipPitch rejects a non-finite shoulder Transform (TEST ONLY).

New in pass 25: the sprint arm clip pitch now returns 0 when the shoulder Transform vectors are
NaN or infinite instead of writing a non-finite shoulder C0.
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


class MovementPass25Round07Test(unittest.TestCase):
    def test_clip_pitch_rejects_nonfinite_transform(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        start = f.index("local function clipPitch")
        end = f.index("local function r6Shoulders", start)
        fn = f[start:end]
        guard = "if tr.XVector.X ~= tr.XVector.X or tr.XVector.Y ~= tr.XVector.Y or math.abs(tr.XVector.X) == math.huge or math.abs(tr.XVector.Y) == math.huge then"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("math.atan2(tr.XVector.Y, tr.XVector.X)"))
        self.assertIn("return 0", fn[fn.index(guard):fn.index("math.atan2", fn.index(guard))])

        def clip_pitch(x, y, sign):
            if x != x or y != y or abs(x) == math.inf or abs(y) == math.inf:
                return 0
            return sign * math.degrees(math.atan2(y, x))

        self.assertEqual(0, clip_pitch(float("nan"), 0.1, 1))
        self.assertEqual(0, clip_pitch(0.1, math.inf, -1))
        self.assertAlmostEqual(math.degrees(math.atan2(0.1, 1.0)), clip_pitch(1.0, 0.1, 1), places=9)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "MoveFeel.luau").read_bytes(),
            (MAP / "Client" / "MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
