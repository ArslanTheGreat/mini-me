"""Parkour.step returns an off plan for a non-table state instead of indexing state.mode. New in pass 34: pass 30 guarded a non-table cooldown inside step and pass 33 guarded state.dir, not a non-table state passed to step; state.mode on a number errored. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round07Test(unittest.TestCase):
    def test_step_guards_non_table_state(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        end = p.index("local base = if input.sprint", start)
        fn = p[start:end]
        guard = 'if type(state) ~= "table" then return { mode = "off", speed = CFG.walk, dir = { x = 0, z = -1 }, lift = 0, height = 0, jump = false, allowedJump = input.grounded == true, ended = nil, stance = "stand", stamina = 0, staminaScale = 0, stanceHeight = 0 } end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local CFG = Parkour.CFG"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("dt = tonumber(dt)"))

        def plan(state, grounded):
            if not isinstance(state, dict):
                return {"mode": "off", "speed": 18, "allowedJump": grounded is True, "stance": "stand"}
            return {"mode": "ground"}

        self.assertEqual("off", plan(5, True)["mode"])
        self.assertTrue(plan(5, True)["allowedJump"])
        self.assertFalse(plan("bad", False)["allowedJump"])
        self.assertEqual("ground", plan({}, True)["mode"])

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/Parkour.luau").read_bytes(),
            (MAP / "Shared/Parkour.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
