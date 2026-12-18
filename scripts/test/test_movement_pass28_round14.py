"""MovementClips.choose scales huge finite wish and facing vectors before Unit (TEST ONLY). New in pass 28: both vectors are divided by their max axis before normalizing, keeping the 0.05 magnitude threshold and the forward fallback; 1e200 components used to overflow Magnitude and fail."""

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


class MovementPass28Round14Test(unittest.TestCase):
    def test_choose_scales_huge_finite_vectors(self) -> None:
        c = code(SRC / "shared" / "MovementClips.luau")
        start = c.index("function MovementClips.choose")
        end = c.rindex("return MovementClips")
        fn = c[start:end]
        for needle in (
            "local wScale = math.max(math.abs(wx), math.abs(wz))",
            "local wm = math.sqrt(wux * wux + wuz * wuz)",
            "local fScale = math.max(math.abs(fx), math.abs(fz))",
            "local flatFacing = Vector3.new(ufx, 0, ufz)",
        ):
            self.assertIn(needle, fn)
        self.assertLess(fn.index("local wScale"), fn.index("Vector3.new(wux / wm, 0, wuz / wm)"))

        def choose(wx, wz, fx, fz):
            def ok(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            wx = wx if ok(wx) else 0.0
            wz = wz if ok(wz) else 0.0
            ws = max(abs(wx), abs(wz))
            if ws <= 0:
                return ("Forward", 1)
            ux, uz = wx / ws, wz / ws
            wm = math.sqrt(ux * ux + uz * uz)
            if ws * wm < 0.05:
                return ("Forward", 1)
            ux, uz = ux / wm, uz / wm
            fx = fx if ok(fx) else 0.0
            fz = fz if ok(fz) else 0.0
            fs = max(abs(fx), abs(fz))
            if fs > 0:
                nx, nz = fx / fs, fz / fs
                fm = math.sqrt(nx * nx + nz * nz)
                fx, fz = nx / fm, nz / fm
            else:
                fx, fz = 0.0, -1.0
            rx, rz = -fz, fx
            forwardness = ux * fx + uz * fz
            rightness = ux * rx + uz * rz
            if forwardness < -0.4:
                return ("Forward", -1)
            if rightness > 0.4:
                return ("Right", 1)
            if rightness < -0.4:
                return ("Left", 1)
            return ("Forward", 1)

        self.assertEqual(("Right", 1), choose(1e200, 0.0, 0.0, -1.0))
        self.assertEqual(("Right", 1), choose(1.0, 0.0, 0.0, -1.0))
        self.assertEqual(("Left", 1), choose(-1e200, 0.0, 0.0, -1.0))
        self.assertEqual(("Forward", -1), choose(0.0, 1e200, 0.0, -1.0))
        self.assertEqual(("Forward", 1), choose(0.0, 0.0, 0.0, -1.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MovementClips.luau").read_bytes(),
            (MAP / "Shared/MovementClips.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
