"""FootIK.targetFor sanitizes non-finite foot coordinates and delta (TEST ONLY). New in pass 28: targetFor now resets non-finite foot values to zero and non-finite delta to zero before building the target; pass 22 round 17 guarded planted weight, not targetFor."""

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


class MovementPass28Round20Test(unittest.TestCase):
    def test_target_for_sanitizes_nonfinite_inputs(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        start = f.index("function FootIK.targetFor")
        end = f.index("local function rayFilter", start)
        fn = f[start:end]
        for needle in (
            "local fx, fy, fz = foot.X, foot.Y, foot.Z",
            "if fx ~= fx or fy ~= fy or fz ~= fz or math.abs(fx) == math.huge or math.abs(fy) == math.huge or math.abs(fz) == math.huge then",
            "fx, fy, fz = 0, 0, 0",
            "local d = tonumber(delta) or 0; if d ~= d or math.abs(d) == math.huge then d = 0 end",
            "return Vector3.new(fx, fy + d, fz)",
        ):
            self.assertIn(needle, fn)

        def target_for(foot, delta):
            def ok(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not all(ok(v) for v in foot):
                fx, fy, fz = 0.0, 0.0, 0.0
            else:
                fx, fy, fz = foot
            d = delta if ok(delta) else 0.0
            return (fx, fy + d, fz)

        self.assertEqual((0.0, 0.3, 0.0), target_for((float("nan"), 1.0, 2.0), 0.3))
        self.assertEqual((1.0, 2.0, 3.0), target_for((1.0, 2.0, 3.0), math.inf))
        self.assertEqual((1.0, 2.3, 3.0), target_for((1.0, 2.0, 3.0), 0.3))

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
