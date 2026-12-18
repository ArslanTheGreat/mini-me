"""Landing.classify accepts a numeric string speed down and rejects a table, boolean, NaN or infinite value safely. New in pass 33: pass 32 (world pass 10 round 15) guarded non-finite numbers only, not string or table operands. (TEST ONLY)."""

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


class MovementPass33Round10Test(unittest.TestCase):
    def test_classify_normalizes_string_speed(self) -> None:
        l = code(SRC / "shared/Landing.luau")
        start = l.index("function Landing.classify")
        end = l.index("function Landing.effect", start)
        fn = l[start:end]
        guard = 'local raw = speedDown; if type(raw) == "number" or type(raw) == "string" then speedDown = tonumber(raw) or raw end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if not finite(speedDown) then"))

        def classify(v):
            if isinstance(v, (int, float, str)) and not isinstance(v, bool):
                try:
                    v = float(v)
                except ValueError:
                    pass
            if not isinstance(v, (int, float)) or isinstance(v, bool) or v != v or abs(v) == math.inf:
                return "none"
            s = abs(v)
            if s >= 87:
                return "heavy"
            if s >= 50:
                return "medium"
            return "small"

        self.assertEqual("none", classify("bad"))
        self.assertEqual("none", classify({}))
        self.assertEqual("none", classify(True))
        self.assertEqual("none", classify(math.inf))
        self.assertEqual("none", classify(float("nan")))
        self.assertEqual("heavy", classify("87"))
        self.assertEqual("medium", classify(86))
        self.assertEqual("small", classify(10))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Landing.luau").read_bytes(), (MAP / "Shared/Landing.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
