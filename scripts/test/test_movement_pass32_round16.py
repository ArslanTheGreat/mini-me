"""PlayerMoves.writeParkour sanitizes plan.stance to a known stance before publishing. New in pass 32: pass 31 round 15 sanitized the plan numbers, not plan.stance; a number or table was published raw as HG_Stance and compared into every later frame. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round16Test(unittest.TestCase):
    def test_write_parkour_sanitizes_stance(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        start = m.index("local function writeParkour")
        end = m.index("local function stepSprint", start)
        block = m[start:end]
        needle = 'local stance = plan.stance; if stance ~= "stand" and stance ~= "crouch" and stance ~= "prone" then stance = "stand" end'
        self.assertIn(needle, block)
        self.assertNotIn('local stance = plan.stance or "stand"', block)
        self.assertLess(block.index(needle), block.index("HG_Stance"))

        def clean(value):
            return value if value in ("stand", "crouch", "prone") else "stand"

        self.assertEqual("stand", clean(3))
        self.assertEqual("stand", clean({"name": "crouch"}))
        self.assertEqual("crouch", clean("crouch"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/PlayerMoves.luau").read_bytes(),
            (MAP / "Client/PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
