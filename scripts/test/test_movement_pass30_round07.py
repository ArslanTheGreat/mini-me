"""SprintStamina.step sanitizes a corrupted stored state.value and state.pause before use. New in pass 30: pass 29 round 08 guarded the dt argument and pass 26 round 15 guarded the PlayerMoves reads, not the stored state fields. (TEST ONLY)."""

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


class MovementPass30Round07Test(unittest.TestCase):
    def test_step_sanitizes_stored_value_and_pause(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index("function SprintStamina.step")
        end = p.index("function SprintStamina.spend", start)
        fn = p[start:end]
        needles = (
            'state.value = tonumber(state.value) or 0; if state.value ~= state.value or math.abs(state.value) == math.huge then state.value = 0 end',
            'state.pause = tonumber(state.pause) or 0; if state.pause ~= state.pause or math.abs(state.pause) == math.huge then state.pause = 0 end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def clean(v):
            return v if isinstance(v, (int, float)) and v == v and abs(v) != math.inf else 0.0

        def step(state, wants_sprint, dt):
            dt = dt if isinstance(dt, (int, float)) and dt == dt and abs(dt) != math.inf and dt >= 0 else 0.0
            state["value"] = clean(state.get("value"))
            state["pause"] = clean(state.get("pause"))
            if wants_sprint and not state.get("exhausted") and state["value"] > 0:
                state["sprinting"] = True
                state["pause"] = 0.0
                state["value"] = max(0.0, state["value"] - dt / 8.0)
                return True
            state["sprinting"] = False
            state["pause"] += dt
            spare = state["pause"] - 0.6
            if spare > 0:
                state["value"] = min(1.0, state["value"] + min(dt, spare) / 6.0)
            return False

        st = {"value": "bad", "pause": float("nan"), "exhausted": False, "sprinting": False}
        self.assertFalse(step(st, False, 1 / 60))
        self.assertEqual(0.0, st["value"])
        self.assertTrue(math.isfinite(st["pause"]))
        st2 = {"value": float("inf"), "pause": 0.0, "exhausted": False, "sprinting": False}
        self.assertFalse(step(st2, True, 1 / 60))
        self.assertEqual(0.0, st2["value"])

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
