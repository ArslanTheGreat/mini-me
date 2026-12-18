"""MovePose.travelAxis A table or boolean along or lateral operand errored inside tonumber.. New in pass 35: pass 33 and pass 34 did not guard these operand types. (TEST ONLY)."""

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


class MovementPass35Round07Test(unittest.TestCase):
    def test_travelaxis_guards_operand_types(self) -> None:
        p = code(SRC / "shared/MovePose.luau")
        start = p.index('function MovePose.travelAxis')
        end = p.index('function MovePose.axisStep', start)
        fn = p[start:end]
        self.assertIn('if type(along) ~= "number" and type(along) ~= "string" then along = 0 end; if type(lateral) ~= "number" and type(lateral) ~= "string" then lateral = 0 end; local f = tonumber(along) or 0; if f ~= f or math.abs(f) == math.huge then f = 0 end', fn)
        self.assertIn('local r = tonumber(lateral) or 0; if r ~= r or math.abs(r) == math.huge then r = 0 end', fn)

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
        self.assertEqual((SRC / "shared/MovePose.luau").read_bytes(), (MAP / "Shared/MovePose.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
