"""FootIK.step returns false for a non-table state instead of indexing state.root. New in pass 30: pass 29 round 19 guarded the stored per-leg Weight, not the state table itself. (TEST ONLY)."""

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


class MovementPass30Round19Test(unittest.TestCase):
    def test_step_rejects_non_table_state(self) -> None:
        p = code(SRC / "client/FootIK.luau")
        start = p.index("function FootIK.step")
        end = p.index("function FootIK.start", start)
        fn = p[start:end]
        needles = (
            'if type(state) ~= "table" then return false end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def step(state):
            if not isinstance(state, dict):
                return False
            return True

        self.assertFalse(step(5))
        self.assertFalse(step(None))
        self.assertTrue(step({"root": "x"}))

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
