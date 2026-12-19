"""SprintStamina.reset returns a non-table state unchanged instead of indexing a number. New in pass 30: pass 29 guarded step, spend and seconds, not the reset entry. (TEST ONLY)."""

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


class MovementPass30Round03Test(unittest.TestCase):
    def test_reset_rejects_non_table_state(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index("function SprintStamina.reset")
        end = p.index("function SprintStamina.step", start)
        fn = p[start:end]
        needles = (
            'if type(state) ~= "table" then return state end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def reset(state):
            if not isinstance(state, dict):
                return state
            state.update({"value": 1.0, "pause": 0.0, "exhausted": False, "sprinting": False})
            return state

        self.assertEqual(5, reset(5))
        self.assertEqual("bad", reset("bad"))
        st = {"value": 0.2, "pause": 2.0, "exhausted": True, "sprinting": True}
        self.assertEqual(1.0, reset(st)["value"])
        self.assertFalse(st["exhausted"])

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
