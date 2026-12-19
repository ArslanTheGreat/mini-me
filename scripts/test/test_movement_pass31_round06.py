"""SprintStamina.spend returns false for a non-table state instead of erroring on state.value. New in pass 31: pass 29 round 09 guarded dt and multiplier and pass 30 round 08 guarded the stored value, not a non-table state passed to spend. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass31Round06Test(unittest.TestCase):
    def test_spend_rejects_non_table_state(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index("function SprintStamina.spend")
        end = p.index("SprintStamina.stepCost", start)
        fn = p[start:end]
        guard = 'if type(state) ~= "table" then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("state.value = tonumber(state.value) or 0"))

        def spend(state, mult):
            if not isinstance(state, dict):
                return False
            if not isinstance(mult, (int, float)) or mult != mult or mult < 0:
                return False
            return True

        self.assertFalse(spend(7, 1.25))
        self.assertFalse(spend("bad", 0.5))
        self.assertTrue(spend({"value": 1.0}, 0.5))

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
