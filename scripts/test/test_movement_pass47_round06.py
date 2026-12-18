"""Movement audit pass 47 round 06: FootDust.updateChunks sanitizes dt (TEST ONLY).

New in pass 06: FootDust.updateChunks integrates age, velocity and spin by dt with no guard; a direct non-number, NaN, negative or infinite dt corrupts every active chunk arc.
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


class MovementPass47Round06Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/FootDust.luau')
        start = p.index('local function updateChunks(dt: number): ()')
        end = p.index('local function showCrater', start)
        fn = p[start:end]
        guard = 'if type(dt) ~= "number" and type(dt) ~= "string" then dt = 0 end; dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("for index = 1, #chunkSlots do"))
        def clean(v):
            if not isinstance(v, (int, float, str)) or isinstance(v, bool):
                return 0.0
            try:
                v = float(v)
            except ValueError:
                return 0.0
            if v != v or abs(v) == math.inf or v < 0:
                return 0.0
            return v
        self.assertEqual(0.0, clean("bad"))
        self.assertEqual(0.0, clean(float("nan")))
        self.assertEqual(0.0, clean(math.inf))
        self.assertEqual(0.0, clean(-0.5))
        self.assertAlmostEqual(0.05, clean("0.05"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/FootDust.luau').read_bytes(), (MAP / 'Client/FootDust.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
