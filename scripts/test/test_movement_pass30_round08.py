"""SprintStamina.spend sanitizes a corrupted stored state.value before draining. New in pass 30: pass 29 round 09 guarded dt and multiplier arguments, not the stored value field. (TEST ONLY)."""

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


class MovementPass30Round08Test(unittest.TestCase):
    def test_spend_sanitizes_stored_value(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index("function SprintStamina.spend")
        end = p.index("SprintStamina.stepCost", start)
        fn = p[start:end]
        needles = (
            'state.value = tonumber(state.value) or 0; if state.value ~= state.value or math.abs(state.value) == math.huge or state.value < 0 then state.value = 0 end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def spend(state, dt, multiplier):
            dt = dt if isinstance(dt, (int, float)) and dt == dt and abs(dt) != math.inf and dt >= 0 else 0.0
            scale = multiplier if isinstance(multiplier, (int, float)) and multiplier == multiplier and abs(multiplier) != math.inf and multiplier >= 0 else 0.0
            raw = state.get("value")
            v = raw if isinstance(raw, (int, float)) and raw == raw and abs(raw) != math.inf and raw >= 0 else 0.0
            state["value"] = v
            if scale <= 0:
                return False
            if v > 0:
                state["value"] = max(0.0, v - (dt / 8.0) * scale)
            else:
                state["value"] = 0.0
                state["exhausted"] = True
            return True

        st = {"value": "bad", "exhausted": False}
        self.assertTrue(spend(st, 1.0, 1.0))
        self.assertEqual(0.0, st["value"])
        self.assertTrue(st["exhausted"])
        st2 = {"value": float("nan"), "exhausted": False}
        self.assertTrue(spend(st2, 1.0, 0.5))
        self.assertEqual(0.0, st2["value"])
        st3 = {"value": 0.5, "exhausted": False}
        self.assertTrue(spend(st3, 0.8, 1.0))
        self.assertAlmostEqual(0.4, st3["value"], places=6)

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
