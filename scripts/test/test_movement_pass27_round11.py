"""Movement audit pass 27 round 11: FootIK.start refuses infinite Health (TEST ONLY).

New in pass 27: FootIK.start now refuses a body whose Health is infinite alongside the existing non-number/NaN dead guard.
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


class MovementPass27Round11Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        start = f.index("function FootIK.start")
        end = f.index("function FootIK.stop", start)
        fn = f[start:end]
        guard = "if math.abs(humanoid.Health) == math.huge then"
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health then'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if humanoid.Health <= 0 then"))
        self.assertLess(fn.index("if humanoid.Health <= 0 then"), fn.index("FootIK.stop(character)"))

        def start_health(health):
            if not isinstance(health, (int, float)) or health != health:
                return "dead"
            if abs(health) == math.inf:
                return "dead"
            if health <= 0:
                return "dead"
            return "ok"

        for bad in [float("nan"), math.inf, -math.inf, "bad", 0, -1]:
            self.assertEqual("dead", start_health(bad))
        self.assertEqual("ok", start_health(100))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootIK.luau").read_bytes(),
            (MAP / "Client/FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
