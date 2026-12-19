"""SprintStamina.spend sanitizes a non-number, NaN, infinite or negative dt and multiplier before draining (TEST ONLY). New in pass 29: pass 26 round 15 guarded PlayerMoves.writeStamina reads, not SprintStamina.spend. (TEST ONLY)."""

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


class MovementPass29Round09Test(unittest.TestCase):
    def test_spend_sanitizes_dt_and_multiplier(self) -> None:
        s = code(SRC / "shared" / "SprintStamina.luau")
        spend = s[s.index("function SprintStamina.spend"):s.index("SprintStamina.stepCost")]
        self.assertIn("dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end", spend)
        self.assertIn("local scale = tonumber(multiplier) or 0; if scale ~= scale or math.abs(scale) == math.huge or scale < 0 then scale = 0 end", spend)
        self.assertNotIn("local scale = math.max(multiplier or 0, 0)", spend)

        def new():
            return {"value": 1.0, "pause": 0.0, "exhausted": False, "sprinting": False}

        def spend(state, dt, multiplier):
            dt = dt if isinstance(dt, (int, float)) and dt == dt and abs(dt) != math.inf and dt >= 0 else 0.0
            scale = multiplier if isinstance(multiplier, (int, float)) and multiplier == multiplier and abs(multiplier) != math.inf and multiplier >= 0 else 0.0
            state["sprinting"] = False
            if scale <= 0:
                return False
            state["pause"] = 0.0
            if state["value"] > 0:
                state["value"] = max(0.0, state["value"] - (dt / 8.0) * scale)
                if state["value"] <= 1e-6:
                    state["value"] = 0.0
                    state["exhausted"] = True
            else:
                state["value"] = 0.0
                state["exhausted"] = True
            return True

        st = new()
        self.assertTrue(spend(st, float("nan"), 1.0))
        self.assertEqual(1.0, st["value"])
        st = new()
        self.assertFalse(spend(st, 1.0, math.inf))
        self.assertEqual(1.0, st["value"])
        st = new()
        self.assertFalse(spend(st, 1.0, float("nan")))
        self.assertEqual(1.0, st["value"])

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
