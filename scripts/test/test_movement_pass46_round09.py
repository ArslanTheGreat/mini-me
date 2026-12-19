"""MoveStride.writeLeg sanitizes offset and lifted before anchor arithmetic and MovePose.legDirection. New in pass 46: pass 44 guarded writeLeg axes; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round09Test(unittest.TestCase):

    def test_write_leg_sanitizes_offset_and_lifted(self) -> None:
        s = code(SRC / "client/MoveStride.luau")
        fn = s[s.index("local function writeLeg"):s.index("local function frame(dt)")]
        g1 = 'if type(offset) ~= "number" and type(offset) ~= "string" then offset = 0 end; offset = tonumber(offset) or 0; if offset ~= offset or math.abs(offset) == math.huge then offset = 0 end'
        g2 = 'if type(lifted) ~= "number" and type(lifted) ~= "string" then lifted = 0 end; lifted = tonumber(lifted) or 0; if lifted ~= lifted or math.abs(lifted) == math.huge then lifted = 0 end'
        self.assertIn(g1, fn)
        self.assertIn(g2, fn)
        call = "local dx, dy, dz = MovePose.legDirection(offset - along, lifted, axisRight, axisForward)"
        self.assertLess(fn.index(g1), fn.index(call))
        self.assertLess(fn.index(g2), fn.index(call))
        def clean(v):
            if not isinstance(v, (int, float, str)) or isinstance(v, bool):
                return 0.0
            try:
                v = float(v)
            except ValueError:
                return 0.0
            return 0.0 if v != v or abs(v) == float("inf") else v
        self.assertEqual(0.0, clean("nan"))
        self.assertEqual(0.0, clean(float("nan")))
        self.assertEqual(1.0, clean("1.0"))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveStride.luau").read_bytes(), (MAP / "Client/MoveStride.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
