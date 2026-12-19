"""MovePose.ease sanitizes a non-finite or non-number current and target before blending (TEST ONLY). New in pass 28: the exported ease helper now clamps both operands; pass 27 round 03 only sanitized state.speed and sprint in step."""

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


class MovementPass28Round02Test(unittest.TestCase):
    def test_ease_sanitizes_current_and_target(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.ease(")
        end = p.index("function MovePose.shortest", start)
        fn = p[start:end]
        self.assertIn("current = tonumber(current) or 0; if current ~= current or math.abs(current) == math.huge then current = 0 end", fn)
        self.assertIn("target = tonumber(target) or current; if target ~= target or math.abs(target) == math.huge then target = current end", fn)

        def ease(current, target, dt, seconds):
            if not isinstance(current, (int, float)) or current != current or abs(current) == math.inf:
                current = 0.0
            if not isinstance(target, (int, float)) or target != target or abs(target) == math.inf:
                target = current
            if not isinstance(dt, (int, float)) or dt != dt or dt <= 0:
                a = 0.0
            elif not isinstance(seconds, (int, float)) or seconds <= 0:
                a = 1.0
            else:
                a = 1.0 - 0.1 ** (dt / seconds)
            return current + (target - current) * a

        good = ease(0.0, 8.0, 1 / 60, 0.3)
        self.assertGreater(good, 0.0)
        self.assertEqual(good, ease(float("nan"), 8.0, 1 / 60, 0.3))
        self.assertEqual(good, ease("bad", 8.0, 1 / 60, 0.3))
        self.assertEqual(4.0, ease(4.0, math.inf, 1 / 60, 0.3))
        self.assertEqual(4.0, ease(4.0, "bad", 1 / 60, 0.3))
        self.assertTrue(math.isfinite(ease(0.0, 8.0, 1 / 60, 0.3)))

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
