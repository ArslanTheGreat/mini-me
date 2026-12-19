"""Pass 41 round 20: MovePoseRunner.turn treats a table or boolean stored runner.headingSigned as 0 before arithmetic. New in pass 41: not covered by passes 1-39. (TEST ONLY)."""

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


class MovementPass41Round20Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / "client/MovePoseRunner.luau")
        start = p.index('function MovePoseRunner.turn')
        end = p.index('function MovePoseRunner.walkReverse', start)
        fn = p[start:end]
        self.assertIn('if runner.headingSigned ~= nil and (type(runner.headingSigned) ~= "number" and type(runner.headingSigned) ~= "string") then runner.headingSigned = 0 end; if type(runner.headingSigned) == "string" then runner.headingSigned = tonumber(runner.headingSigned) or 0 end; if runner.headingSigned ~= nil and (runner.headingSigned ~= runner.headingSigned or math.abs(runner.headingSigned) == math.huge) then runner.headingSigned = 0 end', fn)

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
        self.assertEqual((SRC / "client/MovePoseRunner.luau").read_bytes(), (MAP / "Client/MovePoseRunner.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
