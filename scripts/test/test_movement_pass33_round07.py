"""MoveStride.frame treats an infinite Humanoid Health as dead and restores the stock hips. New in pass 33: pass 25 round 07 guarded NaN Health, not an infinite Health. (TEST ONLY)."""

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


class MovementPass33Round07Test(unittest.TestCase):
    def test_frame_treats_infinite_health_as_dead(self) -> None:
        s = code(SRC / "client/MoveStride.luau")
        start = s.index("local function frame(dt)")
        end = s.index("local function pinHips", start)
        fn = s[start:end]
        self.assertIn('if not humanoid or not humanoid.Parent or not (type(humanoid.Health) == "number" and humanoid.Health > 0) or humanoid.Sit == true or humanoid.PlatformStand == true then', fn)
        guard = "if math.abs(humanoid.Health) == math.huge then\n\t\trestore(state, true)\n\t\treturn\n\tend"
        self.assertIn(guard, fn)
        self.assertLess(fn.index('not (type(humanoid.Health) == "number" and humanoid.Health > 0)'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local posture = humanoid:GetState()"))

        def refused(health):
            ok = isinstance(health, (int, float)) and health == health and abs(health) != math.inf and health > 0
            return not ok

        self.assertTrue(refused(math.inf))
        self.assertTrue(refused(float("nan")))
        self.assertFalse(refused(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveStride.luau").read_bytes(), (MAP / "Client/MoveStride.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
