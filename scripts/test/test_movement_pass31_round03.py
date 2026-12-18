"""MovePose.easeHeadingYaw sanitizes non-number, NaN and infinite yaw and targetYaw before the shortest turn step. New in pass 31: pass 29 guarded shortest and turnToward, not the easeHeadingYaw wrapper that the runner calls every frame. (TEST ONLY)."""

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


class MovementPass31Round03Test(unittest.TestCase):
    def test_ease_heading_yaw_sanitizes_endpoints(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.easeHeadingYaw")
        end = p.index("MovePose.STEP_LIFT", start)
        fn = p[start:end]
        needle = "yaw = tonumber(yaw) or 0; if yaw ~= yaw or math.abs(yaw) == math.huge then yaw = 0 end; targetYaw = tonumber(targetYaw) or 0; if targetYaw ~= targetYaw or math.abs(targetYaw) == math.huge then targetYaw = 0 end"
        self.assertIn(needle, fn)

        def heading_yaw(yaw, target, dt):
            yaw = yaw if isinstance(yaw, (int, float)) and yaw == yaw and abs(yaw) != math.inf else 0.0
            target = target if isinstance(target, (int, float)) and target == target and abs(target) != math.inf else 0.0
            delta = target - yaw
            delta = delta if delta == delta and abs(delta) != math.inf else 0.0
            short = (delta + 180) % 360 - 180
            alpha = 0.0 if not isinstance(dt, (int, float)) or dt != dt or dt <= 0 else 1 - 0.1 ** (dt / 0.18)
            return (yaw + short * alpha + 180) % 360 - 180

        self.assertTrue(math.isfinite(heading_yaw("bad", 90, 1 / 60)))
        self.assertTrue(math.isfinite(heading_yaw(0, math.inf, 1 / 60)))
        self.assertTrue(math.isfinite(heading_yaw(float("nan"), float("nan"), 1 / 60)))
        self.assertAlmostEqual(90.0, heading_yaw(0, 90, 10), places=3)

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
