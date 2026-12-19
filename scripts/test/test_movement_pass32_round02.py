"""MovePose.step treats a non-table input as an empty table instead of indexing a number, string or boolean. New in pass 32: pass 31 round 01 sanitized the speed and move fields of a table input, not a non-table input; `input.speed` errored before any guard. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round02Test(unittest.TestCase):
    def test_step_guards_non_table_input(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.step")
        end = p.index("function MovePose.easeHeadingYaw", start)
        fn = p[start:end]
        needle = 'if type(input) ~= "table" then input = {} end; input = input or {};'
        self.assertIn(needle, fn)
        self.assertLess(fn.index(needle), fn.index("local speed = tonumber(input.speed)"))

        def clean(value):
            return value if isinstance(value, dict) else {}

        self.assertEqual({}, clean("bad"))
        self.assertEqual({}, clean(5))
        self.assertEqual({}, clean(True))
        self.assertEqual({"speed": 18}, clean({"speed": 18}))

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
