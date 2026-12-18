"""SprintStamina.step sanitizes a non-number, NaN, infinite or negative dt before draining (TEST ONLY). New in pass 29: pass 26 round 15 guarded PlayerMoves.writeStamina reads, not SprintStamina.step. (TEST ONLY)."""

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


class MovementPass29Round08Test(unittest.TestCase):
    def test_step_sanitizes_dt(self) -> None:
        s = code(SRC / "shared" / "SprintStamina.luau")
        step = s[s.index("function SprintStamina.step"):s.index("function SprintStamina.spend")]
        guard = "dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end"
        self.assertIn(guard, step)
        self.assertNotIn("dt = math.max(dt or 0, 0)", step)

        def new():
            return {"value": 1.0, "pause": 0.0, "exhausted": False, "sprinting": False}

        def step(state, wants, dt):
            dt = dt if isinstance(dt, (int, float)) and dt == dt and abs(dt) != math.inf and dt >= 0 else 0.0
            if wants and not state["exhausted"] and state["value"] > 0:
                state["sprinting"] = True
                state["pause"] = 0.0
                state["value"] = max(0.0, state["value"] - dt / 8.0)
                if state["value"] <= 1e-6:
                    state["value"] = 0.0
                    state["exhausted"] = True
                return True
            state["sprinting"] = False
            state["pause"] += dt
            spare = state["pause"] - 0.6
            if spare > 0:
                state["value"] = min(1.0, state["value"] + min(dt, spare) / 6.0)
                if state["value"] >= 1.0 - 1e-9:
                    state["value"] = 1.0
                    state["exhausted"] = False
            return False

        st = new()
        self.assertTrue(step(st, True, math.inf))
        self.assertEqual(1.0, st["value"])
        self.assertFalse(st["exhausted"])
        st = new()
        self.assertTrue(step(st, True, float("nan")))
        self.assertEqual(1.0, st["value"])
        self.assertFalse(step(new(), False, "bad"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/SprintStamina.luau").read_bytes(),
            (MAP / "Shared/SprintStamina.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
