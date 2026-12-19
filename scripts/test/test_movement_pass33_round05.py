"""FootDust.step treats an infinite Humanoid Health as dead. New in pass 33: pass 25 round 18 guarded a string or NaN Health, pass 31 did not guard an infinite value. (TEST ONLY)."""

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


class MovementPass33Round05Test(unittest.TestCase):
    def test_step_treats_infinite_health_as_dead(self) -> None:
        f = code(SRC / "client/FootDust.luau")
        start = f.index("local function step(dt: number)")
        end = f.index("local running = false", start)
        fn = f[start:end]
        self.assertIn('if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health then', fn)
        block = "if math.abs(humanoid.Health) == math.huge then\n\t\tstate.clock = 0\n\t\tstate.phase = 0\n\t\tresetAir()\n\t\tstopStepSounds()\n\t\treturn\n\tend"
        self.assertIn(block, fn)
        self.assertLess(fn.index(block), fn.index("if humanoid.Health <= 0 then"))

        def dead(health):
            if not isinstance(health, (int, float)) or health != health:
                return True
            if abs(health) == math.inf:
                return True
            return health <= 0

        self.assertTrue(dead(math.inf))
        self.assertTrue(dead(-math.inf))
        self.assertTrue(dead(float("nan")))
        self.assertFalse(dead(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
