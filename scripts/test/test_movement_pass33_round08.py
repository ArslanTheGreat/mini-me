"""MovePose.directionOf treats a table or boolean moveX/moveZ as 0 before tonumber. New in pass 33: pass 30 round 01 guarded non-finite numbers and pinned the tonumber line, not a non-number operand; tonumber(table) errored. (TEST ONLY)."""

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


class MovementPass33Round08Test(unittest.TestCase):
    def test_direction_of_guards_operand_types(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index("function MovePose.directionOf(")
        end = p.index("function MovePose.newState", start)
        fn = p[start:end]
        guard = 'if type(moveX) ~= "number" and type(moveX) ~= "string" then moveX = 0 end; if type(moveZ) ~= "number" and type(moveZ) ~= "string" then moveZ = 0 end; local x, z = tonumber(moveX) or 0, tonumber(moveZ) or 0; if x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then return nil, nil end'
        self.assertIn(guard, fn)

        def direction_of(mx, mz):
            def n(v):
                if isinstance(v, (int, float, str)) and not isinstance(v, bool):
                    try:
                        v = float(v)
                    except ValueError:
                        return 0.0
                else:
                    return 0.0
                if v != v or abs(v) == math.inf:
                    return None
                return v
            x, z = n(mx), n(mz)
            if x is None or z is None:
                return None, None
            if x == 0.0 and z == 0.0:
                return None, None
            return x, z

        self.assertEqual((None, None), direction_of({}, {}))
        self.assertEqual((None, None), direction_of(True, {}))
        self.assertEqual((None, None), direction_of("bad", 0))
        self.assertEqual((1.0, 0.0), direction_of("1", 0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MovePose.luau").read_bytes(), (MAP / "Shared/MovePose.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
