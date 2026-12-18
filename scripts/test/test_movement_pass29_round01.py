"""MovePose.shortest rejects non-number, NaN and infinite yaw operands and huge finite deltas (TEST ONLY). New in pass 29 for the v794 source: pass 23 round 02 was superseded by the baseline and pass 28 did not guard shortest. (TEST ONLY)."""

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


class MovementPass29Round01Test(unittest.TestCase):
    def test_shortest_sanitizes_operands_and_delta(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        start = p.index("function MovePose.shortest")
        end = p.index("function MovePose.turnToward", start)
        fn = p[start:end]
        for needle in (
            "from = tonumber(from) or 0; if from ~= from or math.abs(from) == math.huge then from = 0 end",
            "to = tonumber(to) or 0; if to ~= to or math.abs(to) == math.huge then to = 0 end",
            "local delta = to - from; if delta ~= delta or math.abs(delta) == math.huge then return 0 end",
            "return (delta + 180) % 360 - 180",
        ):
            self.assertIn(needle, fn)

        def shortest(from_, to):
            if not isinstance(from_, (int, float)) or from_ != from_ or abs(from_) == math.inf:
                from_ = 0.0
            if not isinstance(to, (int, float)) or to != to or abs(to) == math.inf:
                to = 0.0
            delta = to - from_
            if delta != delta or abs(delta) == math.inf:
                return 0.0
            return (delta + 180.0) % 360.0 - 180.0

        self.assertEqual(0.0, shortest(float("nan"), 0.0))
        self.assertEqual(0.0, shortest("bad", 0.0))
        self.assertEqual(0.0, shortest(0.0, math.inf))
        self.assertEqual(0.0, shortest(1e308, -1e308))
        self.assertAlmostEqual(20.0, shortest(170.0, -170.0), places=6)
        self.assertAlmostEqual(-60.0, shortest(30.0, -30.0), places=6)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MovePose.luau").read_bytes(),
            (MAP / "Shared/MovePose.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
