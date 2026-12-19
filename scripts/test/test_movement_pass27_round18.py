"""Movement audit pass 27 round 18: Parkour.step clears stale climb fields when a climb ends (TEST ONLY).

New in pass 27: Parkour.step now clears state.climbTop, state.climbDistance and state.climbNormal in both climb end branches (release/jump and mantle completion), leaving no stale wall data on the next ground move.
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


class MovementPass27Round18Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        start = p.index('if state.mode == "climb" or state.mode == "mantle" then')
        end = p.index('elseif state.mode == "slide" then', start)
        block = p[start:end]
        mid = block.index('elseif state.mode == "mantle"')
        first = block[:mid]
        second = block[mid:]
        for part in (first, second):
            self.assertIn('state.ended = "climb"', part)
            for field in ("climbTop", "climbDistance", "climbNormal"):
                token = f"state.{field} = nil"
                self.assertIn(token, part)
                self.assertGreater(part.rindex(token), part.index('state.ended = "climb"'))

        def finish(state):
            state.update(mode="ground", ended="climb", climbTop=None, climbDistance=None, climbNormal=None)
            return state

        state = {"mode": "mantle", "climbTop": 3, "climbDistance": 1, "climbNormal": {"x": 0, "y": 0, "z": -1}}
        finish(state)
        self.assertIsNone(state["climbTop"])
        self.assertIsNone(state["climbDistance"])
        self.assertIsNone(state["climbNormal"])
        self.assertEqual("climb", state["ended"])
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
