"""FootIK.targetFor replaces a non-vector foot with Vector3.zero before reading its coordinates. New in pass 31: pass 28 round 20 guarded non-finite coordinates and delta, not a nil, number or string foot; reading foot.X on a non-vector errored. (TEST ONLY)."""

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


class MovementPass31Round18Test(unittest.TestCase):
    def test_target_for_guards_non_vector_foot(self) -> None:
        f = code(SRC / "client/FootIK.luau")
        start = f.index("function FootIK.targetFor")
        end = f.index("local function rayFilter", start)
        fn = f[start:end]
        guard = 'if type(foot) ~= "userdata" and type(foot) ~= "table" then foot = Vector3.zero end'
        self.assertIn(guard, fn)
        self.assertIn("local fx, fy, fz = foot.X, foot.Y, foot.Z", fn)
        self.assertLess(fn.index(guard), fn.index("local fx, fy, fz = foot.X, foot.Y, foot.Z"))

        def target_for(foot, delta):
            if not isinstance(foot, dict):
                foot = {"X": 0, "Y": 0, "Z": 0}
            fx = foot["X"] if isinstance(foot["X"], (int, float)) and foot["X"] == foot["X"] and abs(foot["X"]) != math.inf else 0
            fy = foot["Y"] if isinstance(foot["Y"], (int, float)) and foot["Y"] == foot["Y"] and abs(foot["Y"]) != math.inf else 0
            fz = foot["Z"] if isinstance(foot["Z"], (int, float)) and foot["Z"] == foot["Z"] and abs(foot["Z"]) != math.inf else 0
            d = delta if isinstance(delta, (int, float)) and delta == delta and abs(delta) != math.inf else 0
            return fx, fy + d, fz

        self.assertEqual((0.0, 0.3, 0.0), target_for("bad", 0.3))
        self.assertEqual((0.0, 0.0, 0.0), target_for(7, math.inf))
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
