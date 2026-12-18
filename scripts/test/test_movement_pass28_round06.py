"""MoveFeel.armFrame rejects infinite Health before the dead check (TEST ONLY). New in pass 28: armFrame now treats +inf and -inf Health as dead; pass 27 round 09 recaptured shoulders and pass 21 guarded the sprint arm speed, not infinite Health."""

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


class MovementPass28Round06Test(unittest.TestCase):
    def test_armframe_rejects_infinite_health(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        start = f.index("local function armFrame")
        end = f.index("RunService:BindToRenderStep", start)
        fn = f[start:end]
        guard = "if math.abs(humanoid.Health) == math.huge then"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if humanoid.Health <= 0 then"))
        self.assertLess(fn.index("if type(humanoid.Health) ~= \"number\" or humanoid.Health ~= humanoid.Health then"), fn.index(guard))

        def alive(health):
            if not isinstance(health, (int, float)) or health != health:
                return False
            if abs(health) == math.inf:
                return False
            if health <= 0:
                return False
            return True

        self.assertFalse(alive(math.inf))
        self.assertFalse(alive(-math.inf))
        self.assertFalse(alive(float("nan")))
        self.assertFalse(alive("100"))
        self.assertTrue(alive(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveFeel.luau").read_bytes(),
            (MAP / "Client/MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
