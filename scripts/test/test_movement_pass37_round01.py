"""Pass 37 round 01: MoveStride.publish phase and separation treats table or boolean operands safely before tonumber or arithmetic. New in pass 37: not covered by passes 33-36. (TEST ONLY)."""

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


class MovementPass37Round01Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / "client/MoveStride.luau")
        start = p.index('local function publish(character')
        end = p.index('local function restore(entry', start)
        fn = p[start:end]
        self.assertIn('if type(phase) ~= "number" and type(phase) ~= "string" then phase = 0 end; phase = tonumber(phase) or 0; if phase ~= phase or math.abs(phase) == math.huge then phase = 0 end', fn)
        self.assertIn('if type(separation) ~= "number" and type(separation) ~= "string" then separation = 0 end; separation = tonumber(separation) or 0; if separation ~= separation or math.abs(separation) == math.huge then separation = 0 end', fn)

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
        self.assertEqual((SRC / "client/MoveStride.luau").read_bytes(), (MAP / "Client/MoveStride.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
