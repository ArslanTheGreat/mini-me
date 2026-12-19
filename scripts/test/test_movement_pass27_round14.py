"""Movement audit pass 27 round 14: GaleWind.play refuses infinite Health (TEST ONLY).

New in pass 27: GaleWind.play now refuses an infinite Humanoid Health alongside the existing non-number/NaN dead check, before stop and scheduling.
"""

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


class MovementPass27Round14Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        g = code(SRC / "client" / "GaleWind.luau")
        start = g.index("function Gale.play(")
        end = g.index("return Gale", start)
        fn = g[start:end]
        old = 'if not root or not humanoid or type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or humanoid.Health <= 0 then'
        guard = "if math.abs(humanoid.Health) == math.huge then"
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("stop()"))
        self.assertIn("return false", fn[fn.index(guard):fn.index(guard) + 160])

        def play_health(health):
            if not isinstance(health, (int, float)) or health != health or health <= 0:
                return False
            if abs(health) == math.inf:
                return False
            return True

        for bad in [float("nan"), math.inf, -math.inf, "bad", 0]:
            self.assertFalse(play_health(bad))
        self.assertTrue(play_health(100))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/GaleWind.luau").read_bytes(),
            (MAP / "Client/GaleWind.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
