"""MovePose.turnToward treats a table or boolean from/to as 0 before tonumber. New in pass 33: pass 29 round 02 guarded non-finite numbers and pinned the tonumber lines, not a non-number operand; tonumber(table) errored. (TEST ONLY)."""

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


class MovementPass33Round04Test(unittest.TestCase):
    def test_turn_toward_guards_operand_types(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.turnToward(")
        end = p.index("function MovePose.leanFor(", start)
        fn = p[start:end]
        guard = 'if type(from) ~= "number" and type(from) ~= "string" then from = 0 end; if type(to) ~= "number" and type(to) ~= "string" then to = 0 end; from = tonumber(from) or 0; if from ~= from or math.abs(from) == math.huge then from = 0 end; to = tonumber(to) or 0; if to ~= to or math.abs(to) == math.huge then to = 0 end'
        self.assertIn(guard, fn)
        self.assertIn("local next = from + MovePose.shortest(from, to) * MovePose.alpha(dt, seconds)", fn)

        def turn_toward(a, b):
            def n(v):
                if isinstance(v, (int, float, str)) and not isinstance(v, bool):
                    try:
                        v = float(v)
                    except ValueError:
                        return 0.0
                else:
                    return 0.0
                if v != v or abs(v) == math.inf:
                    return 0.0
                return v
            a, b = n(a), n(b)
            return (a + ((b - a + 180.0) % 360.0 - 180.0) * 1.0 + 180.0) % 360.0 - 180.0

        self.assertTrue(math.isfinite(turn_toward({}, "bad")))
        self.assertTrue(math.isfinite(turn_toward(True, {})))
        self.assertEqual(0.0, turn_toward({}, {}))
        self.assertAlmostEqual(-170.0, turn_toward(170.0, -170.0), places=6)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MovePose.luau").read_bytes(), (MAP / "Shared/MovePose.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
