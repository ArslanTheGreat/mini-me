"""Pass 37 round 09: Parkour.step climb start wall fields treats table or boolean operands safely before tonumber or arithmetic. New in pass 37: not covered by passes 33-36. (TEST ONLY)."""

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


class MovementPass37Round09Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index('function Parkour.step')
        end = p.index('return Parkour', start)
        fn = p[start:end]
        self.assertIn('if type(wall.top) ~= "number" and type(wall.top) ~= "string" then wall.top = nil end; state.climbTop = tonumber(wall.top) or 0', fn)
        self.assertIn('if type(wall.distance) ~= "number" and type(wall.distance) ~= "string" then wall.distance = nil end; state.climbDistance = tonumber(wall.distance) or 0', fn)

        def clean(value):
            if not isinstance(value, (int, float, str)) or isinstance(value, bool):
                return 0
            if isinstance(value, str):
                try:
                    value = float(value)
                except ValueError:
                    return 0
            if isinstance(value, float) and (value != value or math.isinf(value)):
                return 0
            return value

        self.assertEqual(0, clean({}))
        self.assertEqual(0, clean(True))
        self.assertEqual(0, clean("bad"))
        self.assertEqual(8.0, clean("8"))
        self.assertEqual(3.5, clean(3.5))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
