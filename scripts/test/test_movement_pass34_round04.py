"""SprintStamina.spend clamps a stored state.value above 1 to 1 before draining. New in pass 34: pass 32 round 08 guarded the exhausted flag and pass 31 round 06 guarded a non-table state, not a stored value above full; draining from 1.5 kept the bar above 100%. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round04Test(unittest.TestCase):
    def test_spend_clamps_value_above_full(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index("function SprintStamina.spend")
        end = p.index("SprintStamina.stepCost", start)
        fn = p[start:end]
        guard = "if state.value > 1 then state.value = 1 end"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if scale <= 0 then"))

        def drain(value, dt=0.5, scale=1.0):
            if not isinstance(value, (int, float)) or value != value or abs(value) == float("inf") or value < 0:
                value = 0.0
            if value > 1:
                value = 1.0
            return max(0.0, value - (dt / 8.0) * scale)

        self.assertAlmostEqual(0.9375, drain(1.5), places=9)
        self.assertAlmostEqual(0.4375, drain(0.5), places=9)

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
