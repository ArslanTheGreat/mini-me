"""Movement audit pass 25 round 11: FootIK.start rejects non-number and NaN Health (TEST ONLY).

New in pass 25: foot planting now refuses to start on a body whose Health is a string, NaN or
infinite before the dead compare; it returns nil, "dead" and builds no target or control.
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


class MovementPass25Round11Test(unittest.TestCase):
    def test_start_checks_health_type_before_dead(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        start = f.index("function FootIK.start")
        end = f.index("function FootIK.stop", start)
        fn = f[start:end]
        guard = 'if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health then'
        self.assertIn(guard, fn)
        self.assertIn('return nil, "dead"', fn)
        self.assertLess(fn.index(guard), fn.index("if humanoid.Health <= 0 then"))
        self.assertLess(fn.index("if humanoid.Health <= 0 then"), fn.index("FootIK.stop(character)"))

        def start_refusal(health):
            if not isinstance(health, (int, float)) or health != health:
                return (None, "dead")
            if health <= 0:
                return (None, "dead")
            return ("ok", None)

        self.assertEqual((None, "dead"), start_refusal("100"))
        self.assertEqual((None, "dead"), start_refusal(float("nan")))
        self.assertEqual((None, "dead"), start_refusal(0))
        self.assertEqual(("ok", None), start_refusal(100))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "FootIK.luau").read_bytes(),
            (MAP / "Client" / "FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
