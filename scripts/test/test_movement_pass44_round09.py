"""FootDust.crossed returns false for non-number or non-finite operands. New in pass 44: pass 27 guarded contactFrames, not crossed operands."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round09Test(unittest.TestCase):

    def test_crossed_requires_finite_numbers(self) -> None:
        s = code(SRC / "client/FootDust.luau")
        fn = s[s.index("local function crossed"):s.index("local function contactFrames")]
        guard = 'if type(prev) ~= "number" or type(curr) ~= "number" or type(at) ~= "number" or prev ~= prev or curr ~= curr or at ~= at or math.abs(prev) == math.huge or math.abs(curr) == math.huge or math.abs(at) == math.huge then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if curr >= prev then"))
        def crossed(prev, curr, at):
            if not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in (prev, curr, at)):
                return False
            if any(v != v or abs(v) == float("inf") for v in (prev, curr, at)):
                return False
            if curr >= prev:
                return prev < at and curr >= at
            return prev < at or curr >= at
        self.assertFalse(crossed(float("nan"), 0.5, 0.4))
        self.assertFalse(crossed(0.2, float("inf"), 0.4))
        self.assertFalse(crossed("0.2", 0.6, 0.4))
        self.assertTrue(crossed(0.2, 0.6, 0.4))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
