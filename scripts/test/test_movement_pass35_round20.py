"""MoveClip.phaseStep A table or boolean phase, dt or speed errored inside tonumber.. New in pass 35: pass 33 and pass 34 did not guard these operand types. (TEST ONLY)."""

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


class MovementPass35Round20Test(unittest.TestCase):
    def test_phasestep_guards_operand_types(self) -> None:
        p = code(SRC / "shared/MoveClip.luau")
        start = p.index('function MoveClip.phaseStep')
        end = p.index('function MoveClip.pose', start)
        fn = p[start:end]
        self.assertIn('if type(phase) ~= "number" and type(phase) ~= "string" then phase = 0 end; local p = tonumber(phase) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end', fn)
        self.assertIn('if type(dt) ~= "number" and type(dt) ~= "string" then dt = 0 end; local stepDt = tonumber(dt) or 0; if stepDt ~= stepDt or math.abs(stepDt) == math.huge or stepDt < 0 then stepDt = 0 end', fn)
        self.assertIn('if type(speed) ~= "number" and type(speed) ~= "string" then speed = 0 end; local v = tonumber(speed) or 0; if v ~= v or math.abs(v) == math.huge then v = 0 end; if v < 0 then v = 0 end', fn)

        def clean(value):
            if not isinstance(value, (int, float, str)) or isinstance(value, bool):
                return 0
            if isinstance(value, str):
                try:
                    value = float(value)
                except ValueError:
                    return 0
            if isinstance(value, float) and value != value:
                return 0
            if isinstance(value, float) and math.isinf(value):
                return 0
            return value

        self.assertEqual(0, clean({})); self.assertEqual(0, clean(True)); self.assertEqual(8.0, clean("8")); self.assertEqual(3.5, clean(3.5))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MoveClip.luau").read_bytes(), (MAP / "Shared/MoveClip.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
