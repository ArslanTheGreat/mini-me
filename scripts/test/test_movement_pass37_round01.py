"""MovePose.easeLift accepts numeric-string current and target operands like ease does. New in pass 37: no earlier pass guarded easeLift operands; a numeric string became 0 instead of the lift value. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass37Round01Test(unittest.TestCase):
    def test_ease_lift_accepts_numeric_strings(self) -> None:
        s = code(SRC / "shared/MovePose.luau")
        start = s.index("function MovePose.easeLift")
        end = s.index("MovePose.TUCK", start)
        fn = s[start:end]
        cur = 'if type(current) ~= "number" and type(current) ~= "string" then current = 0 end; current = tonumber(current) or 0; if current ~= current or math.abs(current) == math.huge then current = 0 end'
        tgt = 'if type(target) ~= "number" and type(target) ~= "string" then target = 0 end; target = tonumber(target) or 0; if target ~= target or math.abs(target) == math.huge then target = 0 end'
        self.assertIn(cur, fn)
        self.assertIn(tgt, fn)
        self.assertLess(fn.index(cur), fn.index("local seconds ="))
        self.assertLess(fn.index(tgt), fn.index("local seconds ="))

        def ease_lift(current, target):
            if not isinstance(current, (int, float, str)) or isinstance(current, bool):
                current = 0
            try:
                current = float(current)
            except (TypeError, ValueError):
                current = 0.0
            if current != current or abs(current) == float("inf"):
                current = 0.0
            if not isinstance(target, (int, float, str)) or isinstance(target, bool):
                target = 0
            try:
                target = float(target)
            except (TypeError, ValueError):
                target = 0.0
            if target != target or abs(target) == float("inf"):
                target = 0.0
            return current, target

        self.assertEqual((0.25, 0.4), ease_lift("0.25", "0.4"))
        self.assertEqual((0.0, 0.0), ease_lift("bad", 0))
        self.assertEqual((0.0, 0.18), ease_lift(None, 0.18))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MovePose.luau").read_bytes(), (MAP / "Shared/MovePose.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
