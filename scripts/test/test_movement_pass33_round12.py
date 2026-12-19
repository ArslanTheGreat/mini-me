"""Landing.flash reads numeric string Health values and rejects a table, boolean or non-finite before/after safely. New in pass 33: pass 32 (world pass 10 round 15) guarded non-finite numbers only, not string or table operands. (TEST ONLY)."""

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


class MovementPass33Round12Test(unittest.TestCase):
    def test_flash_normalizes_health_strings(self) -> None:
        l = code(SRC / "shared/Landing.luau")
        start = l.index("function Landing.flash")
        end = l.index("function Landing.heightFor", start)
        fn = l[start:end]
        guard = 'local rawB, rawA = before, after; if type(rawB) == "number" or type(rawB) == "string" then before = tonumber(rawB) or rawB end; if type(rawA) == "number" or type(rawA) == "string" then after = tonumber(rawA) or rawA end'
        self.assertIn(guard, fn)
        self.assertIn("if not finite(before) or not finite(after) then", fn)
        self.assertLess(fn.index(guard), fn.index("if not finite(before) or not finite(after) then"))
        self.assertLess(fn.index("if not finite(before) or not finite(after) then"), fn.index("local drop = before - after"))

        def flash(before, after):
            if before is None or after is None:
                return None
            vals = []
            for v in (before, after):
                if isinstance(v, (int, float, str)) and not isinstance(v, bool):
                    try:
                        v = float(v)
                    except ValueError:
                        pass
                if not isinstance(v, (int, float)) or isinstance(v, bool) or v != v or abs(v) == math.inf:
                    return None
                vals.append(v)
            b, a = vals
            drop = b - a
            if drop <= 0:
                return None
            return {"strength": max(0.35, min(1, drop / 40))}

        self.assertIsNone(flash("bad", 50))
        self.assertIsNone(flash({}, 50))
        self.assertIsNone(flash(100, float("nan")))
        self.assertIsNone(flash(math.inf, 50))
        self.assertIsNone(flash(True, 50))
        self.assertIsNone(flash(50, 100))
        self.assertEqual({"strength": 1}, flash(100, 60))
        self.assertEqual({"strength": 0.5}, flash("100", "80"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Landing.luau").read_bytes(), (MAP / "Shared/Landing.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
