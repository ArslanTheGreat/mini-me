"""MovePoseRunner.stepLiftTarget sanitizes a non-number, NaN, infinite or negative speed before the quiet check. New in pass 31: pass 26 round 18 guarded moveX/moveZ, not the speed argument; a string errored on the compare and an infinite speed passed the quiet gate. (TEST ONLY)."""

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


class MovementPass31Round13Test(unittest.TestCase):
    def test_step_lift_target_sanitizes_speed(self) -> None:
        raw = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8")
        self.assertEqual(735, len(raw.splitlines()))
        r = code(SRC / "client" / "MovePoseRunner.luau")
        start = r.index("function MovePoseRunner.stepLiftTarget")
        end = r.index("function MovePoseRunner.publishFeel", start)
        fn = r[start:end]
        needle = "speed = tonumber(speed) or 0; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end; if speed < MovePoseRunner.QUIET_SPEED then"
        self.assertIn(needle, fn)
        self.assertLess(fn.index(needle), fn.index("local x = tonumber(moveX)"))

        def gate(speed):
            s = speed if isinstance(speed, (int, float)) else 0
            if s != s or abs(s) == math.inf:
                s = 0
            return s >= 0.6

        self.assertFalse(gate("bad"))
        self.assertFalse(gate(float("nan")))
        self.assertFalse(gate(math.inf))
        self.assertFalse(gate(-3))
        self.assertTrue(gate(18))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MovePoseRunner.luau").read_bytes(),
            (MAP / "Client/MovePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
