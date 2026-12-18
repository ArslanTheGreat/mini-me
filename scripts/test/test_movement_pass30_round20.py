"""Parkour.step rebuilds a missing or non-table state.cooldown before the cooldown decrement loop. New in pass 30: pass 26 round 14 guarded clear's cooldown rebuild and pass 29 round 20 guarded canClimb distance and top, not Parkour.step. (TEST ONLY)."""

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


class MovementPass30Round20Test(unittest.TestCase):
    def test_step_rebuilds_non_table_cooldown(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.step")
        end = p.index("return Parkour", start)
        fn = p[start:end]
        needles = (
            'if type(state.cooldown) ~= "table" then state.cooldown = {} end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def prep(state):
            if not isinstance(state.get("cooldown"), dict):
                state["cooldown"] = {}
            return state["cooldown"]

        st = {"cooldown": 5}
        self.assertEqual({}, prep(st))
        self.assertIsInstance(st["cooldown"], dict)
        st2 = {"cooldown": {"slide": 2.0}}
        self.assertEqual({"slide": 2.0}, prep(st2))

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
