"""MovePose.turnToward sanitizes non-number, NaN and infinite from and to before easing (TEST ONLY). New in pass 29: pass 28 round 02 guarded ease operands, not the turnToward endpoints. (TEST ONLY)."""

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


class MovementPass29Round02Test(unittest.TestCase):
    def test_turn_toward_sanitizes_endpoints(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.turnToward")
        end = p.index("function MovePose.leanFor", start)
        fn = p[start:end]
        self.assertIn("from = tonumber(from) or 0; if from ~= from or math.abs(from) == math.huge then from = 0 end", fn)
        self.assertIn("to = tonumber(to) or 0; if to ~= to or math.abs(to) == math.huge then to = 0 end", fn)
        self.assertIn("local next = from + MovePose.shortest(from, to) * MovePose.alpha(dt, seconds)", fn)

        def shortest(a, b):
            d = b - a
            if d != d or abs(d) == math.inf:
                return 0.0
            return (d + 180.0) % 360.0 - 180.0

        def alpha(dt, seconds):
            if not isinstance(dt, (int, float)) or dt != dt or dt <= 0:
                return 0.0
            return 1.0 - 0.1 ** (dt / seconds)

        def turn_toward(from_, to, dt, seconds):
            if not isinstance(from_, (int, float)) or from_ != from_ or abs(from_) == math.inf:
                from_ = 0.0
            if not isinstance(to, (int, float)) or to != to or abs(to) == math.inf:
                to = 0.0
            nxt = from_ + shortest(from_, to) * alpha(dt, seconds)
            return (nxt + 180.0) % 360.0 - 180.0

        self.assertTrue(math.isfinite(turn_toward(float("nan"), 90.0, 1.0, 0.18)))
        self.assertTrue(math.isfinite(turn_toward("bad", 0.0, 0.1, 0.18)))
        self.assertTrue(math.isfinite(turn_toward(0.0, math.inf, 0.1, 0.18)))
        self.assertAlmostEqual(90.0, turn_toward(0.0, 90.0, 5.0, 0.1), places=6)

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
