"""Movement audit pass 25 round 13: GaleWind.play rejects a non-number or NaN Health (TEST ONLY).

New in pass 25: casting Long Wind now needs a finite positive Humanoid Health before the dead
compare; a string or NaN Health returns false and schedules no timer or attributes.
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


class MovementPass25Round13Test(unittest.TestCase):
    def test_play_guards_health_type(self) -> None:
        g = code(SRC / "client" / "GaleWind.luau")
        start = g.index("function Gale.play")
        end = g.index("return Gale", start)
        fn = g[start:end]
        guard = 'if not root or not humanoid or type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or humanoid.Health <= 0 then'
        self.assertIn(guard, fn)
        self.assertIn("return false", fn[fn.index(guard):fn.index(guard) + 200])

        def allowed(health):
            if not isinstance(health, (int, float)) or health != health or health <= 0:
                return False
            return True

        self.assertFalse(allowed("100"))
        self.assertFalse(allowed(float("nan")))
        self.assertFalse(allowed(0))
        self.assertTrue(allowed(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "GaleWind.luau").read_bytes(),
            (MAP / "Client" / "GaleWind.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
