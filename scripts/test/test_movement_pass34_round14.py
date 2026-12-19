"""PlayerMoves.writeParkour returns for a non-table plan instead of indexing plan.stance. New in pass 34: pass 31 sanitized the plan numbers and pass 32 round 16 guarded plan.stance, not a non-table plan itself; plan.stance on a number errored. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round14Test(unittest.TestCase):
    def test_write_parkour_guards_non_table_plan(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        start = m.index("local function writeParkour(character, plan)")
        end = m.index("local function stepSprint", start)
        fn = m[start:end]
        guard = 'if type(plan) ~= "table" then return end'
        stance = 'local stance = plan.stance; if stance ~= "stand" and stance ~= "crouch" and stance ~= "prone" then stance = "stand" end'
        self.assertIn(guard, fn)
        self.assertIn(stance, fn)
        self.assertLess(fn.index(guard), fn.index(stance))

        def accepts(plan):
            return isinstance(plan, dict)

        self.assertFalse(accepts(5))
        self.assertFalse(accepts("bad"))
        self.assertTrue(accepts({"stance": "stand"}))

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
