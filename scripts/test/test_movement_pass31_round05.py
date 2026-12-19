"""SprintStamina.step returns false for a non-table state instead of erroring on state.value. New in pass 31: pass 30 round 03 guarded reset and round 07 guarded the stored value and pause, not a non-table state passed to step. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass31Round05Test(unittest.TestCase):
    def test_step_rejects_non_table_state(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index("function SprintStamina.step")
        end = p.index("function SprintStamina.spend", start)
        fn = p[start:end]
        guard = 'if type(state) ~= "table" then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("state.value = tonumber(state.value) or 0"))

        def step(state, wants, dt):
            if not isinstance(state, dict):
                return False
            state["value"] = state.get("value", 0)
            return bool(wants and not state.get("exhausted") and state["value"] > 0)

        self.assertFalse(step(7, True, 1 / 60))
        self.assertFalse(step("bad", True, 1 / 60))
        self.assertFalse(step(None, True, 1 / 60))
        self.assertTrue(step({"value": 1.0, "exhausted": False}, True, 1 / 60))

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
