"""Movement audit pass 26 round 04: MoveStride.publish rejects non-finite stride proof values (TEST ONLY).

New in pass 26: the active branch of the stride proof publisher now sanitizes a non-number, NaN
or infinite phase, separation, cadence or speed to 0 before rounding, so the HG_Stride* proof
attributes cannot carry NaN. Pass 25 round 17 only cleared the inactive branch.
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


class MovementPass26Round04Test(unittest.TestCase):
    def test_publish_rejects_nonfinite_active_values(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        start = s.index("local function publish(")
        end = s.index("local function restore(", start)
        fn = s[start:end]
        for name in ("phase", "separation", "cadence", "speed"):
            guard = f'{name} = tonumber({name}) or 0; if {name} ~= {name} or math.abs({name}) == math.huge then {name} = 0 end'
            self.assertIn(guard, fn)
            self.assertLess(fn.index("if active then"), fn.index(guard))
            self.assertLess(fn.index(guard), fn.index(f'character:SetAttribute("HG_Stride{name.capitalize()}"'))

        def finite(v):
            v = v if isinstance(v, (int, float)) else 0.0
            if v != v or abs(v) == math.inf:
                v = 0.0
            return v

        self.assertEqual(0.0, finite(float("nan")))
        self.assertEqual(0.0, finite(-math.inf))
        self.assertEqual(2.04, round(finite(2.04), 2))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "MoveStride.luau").read_bytes(),
            (MAP / "Client" / "MoveStride.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
