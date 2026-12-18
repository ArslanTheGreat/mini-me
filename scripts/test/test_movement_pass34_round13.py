"""MoveFeel.publishArms round1 rounds negative half-way ties away from zero. New in pass 34: pass 13 fixed the symmetric tie rounding in MovePoseRunner proof writes and pass 24 guarded non-finite values in MoveFeel, not the one-decimal rounding itself; -1.25 read -1.2 instead of -1.3. (TEST ONLY)."""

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


class MovementPass34Round13Test(unittest.TestCase):
    def test_round1_is_symmetric_for_negative_ties(self) -> None:
        m = code(SRC / "client/MoveFeel.luau")
        start = m.index("local function round1(v)")
        end = m.index("character:SetAttribute(\"HG_RunArmsWeight\"", start)
        fn = m[start:end]
        self.assertIn("local x = finiteValue(v) * 10", fn)
        self.assertIn("if x < 0 then", fn)
        self.assertIn("return -math.floor(-x + 0.5) / 10", fn)
        self.assertIn("return math.floor(x + 0.5) / 10", fn)

        def round1(v):
            if not isinstance(v, (int, float)) or v != v or abs(v) == math.inf:
                v = 0.0
            x = v * 10
            if x < 0:
                return -math.floor(-x + 0.5) / 10
            return math.floor(x + 0.5) / 10

        self.assertEqual(1.3, round1(1.25))
        self.assertEqual(-1.3, round1(-1.25))
        self.assertEqual(-45.1, round1(-45.05))
        self.assertEqual(45.1, round1(45.05))
        self.assertEqual(0.0, round1("bad"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveFeel.luau").read_bytes(),
            (MAP / "Client/MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
