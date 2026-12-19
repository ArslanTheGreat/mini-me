"""Movement audit pass 47 round 03: FootDust.puff sanitizes the emit count (TEST ONLY).

New in pass 03: FootDust.puff guards the puff position but passes count straight into math.floor; a table, boolean, NaN or infinite count errors or emits nothing sane.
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


class MovementPass47Round03Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/FootDust.luau')
        start = p.index('local function puff(at: Vector3')
        end = p.index('local function finitePosition', start)
        fn = p[start:end]
        guard = 'if type(count) ~= "number" and type(count) ~= "string" then count = 1 end; count = tonumber(count) or 1; if count ~= count or math.abs(count) == math.huge then count = 1 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("emitter:Emit(math.max(1, math.floor(count + 0.5)))"))
        def emitted(v):
            if not isinstance(v, (int, float, str)) or isinstance(v, bool):
                v = 1
            else:
                try:
                    v = float(v)
                except ValueError:
                    v = 1.0
            if v != v or abs(v) == math.inf:
                v = 1.0
            return max(1, math.floor(v + 0.5))
        self.assertEqual(1, emitted(float("nan")))
        self.assertEqual(1, emitted({}))
        self.assertEqual(4, emitted("3.6"))
        self.assertEqual(1, emitted(0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/FootDust.luau').read_bytes(), (MAP / 'Client/FootDust.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
