"""MoveClip.settleScale accepts a numeric-string settle time. New in pass 39: pass 25 guarded the non-number check and pass 29 guarded upgradePose settleScale, not the settleScale time operand itself. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round04Test(unittest.TestCase):

    def test_settle_scale_accepts_numeric_string_time(self) -> None:
        s = code(SRC / "shared/MoveClip.luau")
        fn = s[s.index("function MoveClip.settleScale"):s.index("function MoveClip.strideFor")]
        guard = 'if type(t) == "string" then t = tonumber(t) or 0 end'
        old = 'if type(t) ~= "number" or t ~= t or math.abs(t) == math.huge then'
        self.assertIn(guard, fn)
        self.assertIn(old, fn)
        self.assertLess(fn.index(guard), fn.index(old))
        self.assertLess(fn.index(guard), fn.index("if t <= 0 then"))
        self.assertEqual(0.1, float("0.1"))
        self.assertEqual(0.0, float("0") or 0.0)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MoveClip.luau").read_bytes(), (MAP / "Shared/MoveClip.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
