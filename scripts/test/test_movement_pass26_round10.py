"""Movement audit pass 26 round 10: SprintWind.setGaleRate rejects non-finite emitter lifetime (TEST ONLY).

New in pass 26: the gale emitter rate now sanitizes a non-number, NaN or infinite Lifetime Min
or Max to 0 before the span, so long wind keeps a finite Rate instead of NaN. Pass 18 round 14
sanitized the published timer attributes and emitter count; the lifetime read was open.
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


class MovementPass26Round10Test(unittest.TestCase):
    def test_set_gale_rate_sanitizes_lifetime(self) -> None:
        s = code(SRC / "client" / "SprintWind.luau")
        start = s.index("local function setGaleRate")
        end = s.index("local function clearHost", start)
        fn = s[start:end]
        self.assertIn("local rawLo, rawHi = life.Min, life.Max; if type(rawLo) ~= \"number\" and type(rawLo) ~= \"string\" then rawLo = 0 end; if type(rawHi) ~= \"number\" and type(rawHi) ~= \"string\" then rawHi = 0 end; local lo, hi = tonumber(rawLo) or 0, tonumber(rawHi) or 0", fn)
        self.assertIn("if lo ~= lo or math.abs(lo) == math.huge then lo = 0 end", fn)
        self.assertIn("if hi ~= hi or math.abs(hi) == math.huge then hi = 0 end", fn)
        self.assertIn("local span = math.max(0.1, (lo + hi) * 0.5)", fn)
        self.assertLess(fn.index("if lo ~= lo"), fn.index("local span"))
        self.assertLess(fn.index("if hi ~= hi"), fn.index("local span"))

        def rate(count, lo, hi):
            def finite(v):
                v = v if isinstance(v, (int, float)) else 0.0
                return 0.0 if v != v or abs(v) == math.inf else v
            span = max(0.1, (finite(lo) + finite(hi)) * 0.5)
            return count / span

        self.assertEqual(10.0, rate(1, float("nan"), float("nan")))
        self.assertEqual(10.0, rate(1, math.inf, -math.inf))
        self.assertEqual(1 / 0.55, rate(1, 0.52, 0.58))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "SprintWind.luau").read_bytes(),
            (MAP / "Client" / "SprintWind.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
