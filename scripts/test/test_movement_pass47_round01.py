"""Movement audit pass 47 round 01: FootDust.num sanitizes NumberRange operands (TEST ONLY).

New in pass 01: FootDust.num passes min and max straight to NumberRange.new; a non-number, NaN or infinite endpoint errors or builds a corrupt emitter size.
"""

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


class MovementPass47Round01Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/FootDust.luau')
        start = p.index('local function num(min: number, max: number): NumberRange')
        end = p.index('local function seq(min: number, max: number): NumberSequence', start)
        fn = p[start:end]
        guard = 'if type(min) ~= "number" and type(min) ~= "string" then min = 0 end; if type(max) ~= "number" and type(max) ~= "string" then max = 0 end; min = tonumber(min) or 0; max = tonumber(max) or 0; if min ~= min or math.abs(min) == math.huge then min = 0 end; if max ~= max or math.abs(max) == math.huge then max = 0 end; if max < min then max = min end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("return NumberRange.new(min, max)"))
        def clean(lo, hi):
            def one(v):
                if not isinstance(v, (int, float, str)) or isinstance(v, bool):
                    return 0.0
                try:
                    v = float(v)
                except ValueError:
                    return 0.0
                return 0.0 if v != v or math.isinf(v) else v
            a, b = one(lo), one(hi)
            return (a, max(a, b))
        self.assertEqual((0.0, 2.0), clean({}, 2))
        self.assertEqual((0.0, 0.0), clean(float("nan"), math.inf))
        self.assertEqual((0.45, 1.25), clean("0.45", "1.25"))
        self.assertEqual((2.0, 2.0), clean(2, 1))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/FootDust.luau').read_bytes(), (MAP / 'Client/FootDust.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
