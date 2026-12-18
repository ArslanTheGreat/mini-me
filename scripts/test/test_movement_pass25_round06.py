"""Movement audit pass 25 round 06: MoveFeel.armFrame checks Health type before <= 0 (TEST ONLY).

New in pass 25: the sprint arm frame now rejects a string or NaN Health before the dead
comparison, so a bad Health value clears the sprint arms instead of raising or passing.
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


class MovementPass25Round06Test(unittest.TestCase):
    def test_armframe_guards_health_type_before_comparison(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        start = f.index("local function armFrame")
        end = f.index("RunService:BindToRenderStep", start)
        fn = f[start:end]
        guard = 'if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health then'
        self.assertIn(guard, fn)
        self.assertIn("if humanoid.Health <= 0 then", fn)
        self.assertLess(fn.index(guard), fn.index("if humanoid.Health <= 0 then"))

        def dead_or_bad(health):
            if not isinstance(health, (int, float)) or health != health:
                return True
            return health <= 0

        self.assertTrue(dead_or_bad(None))
        self.assertTrue(dead_or_bad("100"))
        self.assertTrue(dead_or_bad(float("nan")))
        self.assertTrue(dead_or_bad(0))
        self.assertFalse(dead_or_bad(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "MoveFeel.luau").read_bytes(),
            (MAP / "Client" / "MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
