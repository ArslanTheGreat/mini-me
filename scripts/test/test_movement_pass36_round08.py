"""FootDust.canStep requires grounded to be boolean true so a truthy string cannot fire a step. New in pass 36: pass 30 round 15 guarded a non-finite speed, not a truthy non-boolean grounded flag; canStep(18, "yes") returned true. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round08Test(unittest.TestCase):
    def test_can_step_requires_boolean_grounded(self) -> None:
        p = code(SRC / "client/FootDust.luau")
        start = p.index("local function canStep")
        end = p.index("FootDust.CRATER =", start)
        fn = p[start:end]
        self.assertIn("if grounded ~= true then", fn)
        self.assertLess(fn.index("if grounded ~= true then"), fn.index("local s = tonumber(speed)"))

        def can_step(speed, grounded):
            if grounded is not True:
                return False
            s = speed if isinstance(speed, (int, float)) else 0.0
            if s != s or abs(s) == float("inf"):
                s = 0.0
            return s >= 4.0

        self.assertFalse(can_step(18.0, "yes"))
        self.assertFalse(can_step(18.0, 1))
        self.assertFalse(can_step(18.0, None))
        self.assertTrue(can_step(18.0, True))
        self.assertFalse(can_step(18.0, False))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
