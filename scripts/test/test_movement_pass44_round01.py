"""MovePose.step accepts a numeric-string stored state.yaw instead of resetting it to 0. New in pass 44: no earlier pass guarded numeric-string yaw in step; pass 32 round 3 guarded non-table state only. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round01Test(unittest.TestCase):

    def test_step_accepts_numeric_string_yaw(self) -> None:
        s = code(SRC / "shared/MovePose.luau")
        fn = s[s.index("function MovePose.step"):s.index("function MovePose.easeHeadingYaw")]
        guard = 'if type(state.yaw) == "string" then state.yaw = tonumber(state.yaw) or 0 end'
        old = 'if type(state.yaw) ~= "number" or state.yaw ~= state.yaw or math.abs(state.yaw) == math.huge then state.yaw = 0 end'
        self.assertIn(guard, fn)
        self.assertIn(old, fn)
        self.assertLess(fn.index(guard), fn.index(old))

        def yaw_in(raw):
            yaw = raw
            if isinstance(yaw, str):
                yaw = tonumber_sim(yaw) or 0
            if not isinstance(yaw, (int, float)) or isinstance(yaw, bool) or yaw != yaw or abs(yaw) == float("inf"):
                yaw = 0
            return yaw

        self.assertEqual(45.0, yaw_in("45"))
        self.assertEqual(0.0, yaw_in("bad"))
        self.assertEqual(12.5, yaw_in(12.5))
        self.assertEqual(0.0, yaw_in(None))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MovePose.luau").read_bytes(), (MAP / "Shared/MovePose.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


def tonumber_sim(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        try:
            return float(v)
        except ValueError:
            return None
    return None


if __name__ == "__main__":
    unittest.main()
