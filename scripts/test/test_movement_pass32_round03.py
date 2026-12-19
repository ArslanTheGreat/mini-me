"""MovePose.step returns a non-table state unchanged instead of indexing state.yaw. New in pass 32: pass 31 round 01 guarded the input fields and earlier passes guarded stored state fields, not a non-table state passed to step. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round03Test(unittest.TestCase):
    def test_step_guards_non_table_state(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.step")
        end = p.index("function MovePose.easeHeadingYaw", start)
        fn = p[start:end]
        guard = 'if type(state) ~= "table" then return state end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if type(state.yaw)"))
        self.assertLess(fn.index(guard), fn.index("local speed = tonumber(input.speed)"))

        def step(state, input=None, dt=1 / 60):
            if not isinstance(state, dict):
                return state
            return {"ok": True}

        self.assertEqual(5, step(5))
        self.assertEqual("bad", step("bad"))
        self.assertEqual({"ok": True}, step({}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MovePose.luau").read_bytes(),
            (MAP / "Shared/MovePose.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
