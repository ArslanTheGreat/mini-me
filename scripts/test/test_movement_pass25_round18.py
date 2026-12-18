"""Movement audit pass 25 round 18: FootDust.step checks Health type before the dead compare (TEST ONLY).

New in pass 25: the footstep and landing loop now stops on a string or NaN Health before the
dead comparison, so a bad Health value cannot raise or keep a stale step phase alive.
"""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass25Round18Test(unittest.TestCase):
    def test_step_checks_health_type_before_dead(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        start = d.index("local function step(dt: number)")
        end = d.index("local running = false", start)
        fn = d[start:end]
        guard = 'if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health then'
        self.assertIn(guard, fn)
        self.assertIn("if humanoid.Health <= 0 then", fn)
        self.assertLess(fn.index(guard), fn.index("if humanoid.Health <= 0 then"))
        self.assertLess(fn.index("if humanoid.Health <= 0 then"), fn.index("local hstate = humanoid:GetState()"))

        def bad_health(health):
            if not isinstance(health, (int, float)) or health != health:
                return True
            return False

        self.assertTrue(bad_health("100"))
        self.assertTrue(bad_health(float("nan")))
        self.assertFalse(bad_health(0))
        self.assertFalse(bad_health(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "FootDust.luau").read_bytes(),
            (MAP / "Client" / "FootDust.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
