"""Landing.heightFor accepts a numeric string speed down and returns 0 for a table, boolean or non-finite value safely. New in pass 33: pass 32 world pass 10 round 15 and pass 33 world pass 11 round 2 guarded non-finite numbers only, not string or table operands. (TEST ONLY)."""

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


class MovementPass33Round20Test(unittest.TestCase):
    def test_height_for_normalizes_string_speed(self) -> None:
        l = code(SRC / "shared/Landing.luau")
        start = l.index("function Landing.heightFor")
        end = len(l)
        fn = l[start:end]
        guard = 'local raw = speedDown; if type(raw) == "number" or type(raw) == "string" then speedDown = tonumber(raw) or raw end'
        self.assertIn(guard, fn)
        self.assertIn("if not finite(speedDown) then", fn)
        self.assertIn("return (math.abs(speedDown) ^ 2) / (2 * 196.2)", fn)
        self.assertLess(fn.index(guard), fn.index("if not finite(speedDown) then"))
        self.assertLess(fn.index("if not finite(speedDown) then"), fn.index("return (math.abs(speedDown) ^ 2)"))

        def height(v):
            if isinstance(v, (int, float, str)) and not isinstance(v, bool):
                try:
                    v = float(v)
                except ValueError:
                    pass
            if not isinstance(v, (int, float)) or isinstance(v, bool) or v != v or abs(v) == math.inf:
                return 0.0
            return (abs(v) ** 2) / (2 * 196.2)

        self.assertEqual(0.0, height("bad"))
        self.assertEqual(0.0, height({}))
        self.assertEqual(0.0, height(True))
        self.assertEqual(0.0, height(math.inf))
        self.assertEqual(0.0, height(float("nan")))
        self.assertAlmostEqual(87 ** 2 / (2 * 196.2), height("87"), places=6)
        self.assertAlmostEqual(87 ** 2 / (2 * 196.2), height(-87), places=6)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Landing.luau").read_bytes(), (MAP / "Shared/Landing.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
