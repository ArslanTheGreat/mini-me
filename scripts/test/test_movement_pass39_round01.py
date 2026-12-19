"""MovePose.easeLift accepts numeric-string current and target operands like ease does. New in pass 39: no earlier pass guarded easeLift operands; a numeric string became 0 instead of the lift value. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


def tonumber_sim(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        try:
            return float(v)
        except ValueError:
            return None
    return None


class MovementPass39Round01Test(unittest.TestCase):

    def test_ease_lift_accepts_numeric_strings(self) -> None:
        s = code(SRC / "shared/MovePose.luau")
        fn = s[s.index("function MovePose.easeLift"):s.index("MovePose.TUCK")]
        cur = 'if type(current) ~= "number" and type(current) ~= "string" then current = 0 end; current = tonumber(current) or 0; if current ~= current or math.abs(current) == math.huge then current = 0 end'
        tgt = 'if type(target) ~= "number" and type(target) ~= "string" then target = 0 end; target = tonumber(target) or 0; if target ~= target or math.abs(target) == math.huge then target = 0 end'
        self.assertIn(cur, fn)
        self.assertIn(tgt, fn)
        self.assertLess(fn.index(cur), fn.index("local seconds ="))
        self.assertLess(fn.index(tgt), fn.index("local seconds ="))
        self.assertEqual(0.4, (tonumber_sim("0.4") or 0.0))
        self.assertEqual(0.0, (tonumber_sim("bad") or 0.0))
        self.assertEqual(0.18, (tonumber_sim(0.18) or 0.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/MovePose.luau").read_bytes(), (MAP / "Shared/MovePose.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
