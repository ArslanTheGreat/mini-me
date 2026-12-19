"""MovePose.ease treats a table or boolean current/target as 0 before tonumber. New in pass 33: pass 28 round 02 guarded non-finite numbers and pinned the tonumber lines, not a non-number operand; tonumber(table) errored. (TEST ONLY)."""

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


class MovementPass33Round01Test(unittest.TestCase):
    def test_ease_guards_operand_types(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.ease(")
        end = p.index("function MovePose.shortest(", start)
        fn = p[start:end]
        guard = 'if type(current) ~= "number" and type(current) ~= "string" then current = 0 end; if type(target) ~= "number" and type(target) ~= "string" then target = current end; current = tonumber(current) or 0; if current ~= current or math.abs(current) == math.huge then current = 0 end; target = tonumber(target) or current; if target ~= target or math.abs(target) == math.huge then target = current end'
        self.assertIn(guard, fn)
        self.assertIn("return current + (target - current) * MovePose.alpha(dt, seconds)", fn)

        def ease(current, target, dt=1 / 60, seconds=0.3):
            if not isinstance(current, (int, float, str)) or isinstance(current, bool):
                current = 0
            elif isinstance(current, str):
                try:
                    current = float(current)
                except ValueError:
                    current = 0.0
            if not isinstance(target, (int, float, str)) or isinstance(target, bool):
                target = current
            elif isinstance(target, str):
                try:
                    target = float(target)
                except ValueError:
                    target = current
            if not isinstance(current, (int, float)) or current != current or abs(current) == math.inf:
                current = 0.0
            if not isinstance(target, (int, float)) or target != target or abs(target) == math.inf:
                target = current
            a = 1.0 - 0.1 ** (dt / seconds)
            return current + (target - current) * a

        self.assertAlmostEqual(0.0, ease({}, {}, dt=0.3, seconds=0.3))
        self.assertAlmostEqual(0.0, ease(True, {}, dt=0.3, seconds=0.3))
        self.assertAlmostEqual(7.2, ease("0", "8", dt=0.3, seconds=0.3))
        self.assertEqual(8.0, ease(8.0, 8.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MovePose.luau").read_bytes(), (MAP / "Shared/MovePose.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
