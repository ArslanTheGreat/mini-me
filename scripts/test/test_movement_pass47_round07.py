"""Movement audit pass 47 round 07: FootIK.plan rejects an overflowed delta (TEST ONLY).

New in pass 07: FootIK.plan checks restY, groundY and sole individually but not the delta after subtraction; huge opposite values overflow to infinite delta and pass the step limits.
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


class MovementPass47Round07Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/FootIK.luau')
        start = p.index('function FootIK.plan(restY: number, groundY, sole: number?)')
        end = p.index('function FootIK.targetFor', start)
        fn = p[start:end]
        guard = 'if delta ~= delta or math.abs(delta) == math.huge then return nil, "bad numbers" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if math.abs(delta) <= FootIK.TOLERANCE then"))
        def plan(rest, ground, sole=0.6):
            if any(v != v or abs(v) == math.inf for v in (rest, ground, sole)):
                return (None, "bad numbers")
            delta = (ground + sole) - rest
            if delta != delta or abs(delta) == math.inf:
                return (None, "bad numbers")
            if abs(delta) <= 0.05:
                return (None, "flat")
            return (delta, None)
        self.assertEqual((None, "bad numbers"), plan(1e308, -1e308))
        self.assertEqual((None, "flat"), plan(1.0, 0.4, 0.6))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/FootIK.luau').read_bytes(), (MAP / 'Client/FootIK.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
