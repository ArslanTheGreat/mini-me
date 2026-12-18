"""SprintStamina.step clamps a stored state.value above 1 to 1 before the sprint branch. New in pass 34: pass 32 round 06 clamped a finite negative stored value to 0, not a finite value above full; a stored 1.5 reported more than a full bar. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round03Test(unittest.TestCase):
    def test_step_clamps_value_above_full(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index("function SprintStamina.step")
        end = p.index("function SprintStamina.spend", start)
        fn = p[start:end]
        negative = "if state.value < 0 then state.value = 0 end"
        upper = "if state.value > 1 then state.value = 1 end"
        self.assertIn(negative, fn)
        self.assertIn(upper, fn)
        self.assertLess(fn.index(negative), fn.index(upper))
        self.assertLess(fn.index(upper), fn.index("if wantsSprint == true"))

        def clean(value):
            if not isinstance(value, (int, float)) or value != value or abs(value) == float("inf"):
                value = 0.0
            if value < 0:
                value = 0.0
            if value > 1:
                value = 1.0
            return value

        self.assertEqual(1.0, clean(1.5))
        self.assertEqual(1.0, clean(9.0))
        self.assertEqual(0.4, clean(0.4))
        self.assertEqual(0.0, clean(-1.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/SprintStamina.luau").read_bytes(),
            (MAP / "Shared/SprintStamina.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
