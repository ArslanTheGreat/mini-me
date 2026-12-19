"""MovePose.step treats non-boolean deferYaw and deferRows flags as false instead of truthy. New in pass 34: pass 10 and pass 12 pinned the two defer flag lines and pass 32/33 guarded other step inputs, not a string or number flag; a truthy string skipped the yaw and row eases. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round18Test(unittest.TestCase):
    def test_step_guards_non_boolean_defer_flags(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.step")
        end = p.index("function MovePose.", start + 10)
        fn = p[start:end]
        guard = 'if type(input.deferYaw) ~= "boolean" then input.deferYaw = false end; if type(input.deferRows) ~= "boolean" then input.deferRows = false end'
        self.assertIn(guard, fn)
        self.assertIn("if not input.deferYaw then", fn)
        self.assertIn("if not input.deferRows then", fn)
        self.assertLess(fn.index(guard), fn.index("local speed = tonumber(input.speed)"))
        self.assertLess(fn.index(guard), fn.index("local name, yaw = MovePose.directionOf"))

        def clean(inp):
            inp = dict(inp)
            if not isinstance(inp.get("deferYaw"), bool):
                inp["deferYaw"] = False
            if not isinstance(inp.get("deferRows"), bool):
                inp["deferRows"] = False
            return inp

        self.assertTrue(clean({"deferYaw": "yes"})["deferYaw"] is False)
        self.assertTrue(clean({"deferRows": 1})["deferRows"] is False)
        self.assertTrue(clean({"deferYaw": True})["deferYaw"] is True)
        self.assertTrue(clean({"deferRows": True})["deferRows"] is True)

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
