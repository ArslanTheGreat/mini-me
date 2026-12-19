"""Movement audit pass 47 round 19: MoveClip.swingAt accepts a numeric-string phase (TEST ONLY).

New in pass 19: MoveClip.swingAt rejects every non-number phase, so a numeric string from an attribute or command is treated as rest instead of phase 0.25.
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


class MovementPass47Round19Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'shared/MoveClip.luau')
        start = p.index('function MoveClip.swingAt(p: number): number')
        end = p.index('function MoveClip.settleScale', start)
        fn = p[start:end]
        guard = 'if type(p) == "string" then p = tonumber(p) or 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if type(p) ~= \"number\" or p ~= p or math.abs(p) == math.huge then p = 0 end"))
        def swing(phase):
            if isinstance(phase, str):
                try:
                    phase = float(phase)
                except ValueError:
                    phase = 0.0
            if not isinstance(phase, (int, float)) or isinstance(phase, bool):
                phase = 0.0
            if phase != phase or abs(phase) == math.inf:
                phase = 0.0
            u = phase + 0.029 * math.sin(4 * math.pi * phase)
            base = math.sin(2 * math.pi * u)
            return base * (1 + 0.05 * abs(base) ** 3)
        self.assertGreater(swing("0.25"), 0.5)
        self.assertAlmostEqual(swing("0.25"), swing(0.25), places=12)
        self.assertEqual(0.0, swing("bad"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'shared/MoveClip.luau').read_bytes(), (MAP / 'Shared/MoveClip.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
