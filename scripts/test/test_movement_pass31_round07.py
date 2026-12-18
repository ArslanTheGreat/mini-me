"""SprintStamina.step sanitizes a non-boolean state.exhausted to false. New in pass 31: pass 30 round 07 guarded stored value and pause, not the exhausted flag; a string or number there blocked sprint forever until a full refill. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass31Round07Test(unittest.TestCase):
    def test_step_sanitizes_exhausted_flag(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index("function SprintStamina.step")
        end = p.index("function SprintStamina.spend", start)
        fn = p[start:end]
        guard = 'if type(state.exhausted) ~= "boolean" then state.exhausted = false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if wantsSprint == true and not state.exhausted and state.value > 0 then"))

        def step(state, wants, dt):
            if not isinstance(state.get("exhausted"), bool):
                state["exhausted"] = False
            if wants and not state["exhausted"] and state["value"] > 0:
                state["value"] = max(0.0, state["value"] - dt / 8.0)
                return True
            return False

        st = {"value": 1.0, "exhausted": "yes"}
        self.assertTrue(step(st, True, 1 / 60))
        self.assertFalse(st["exhausted"])
        st2 = {"value": 1.0, "exhausted": 0}
        self.assertTrue(step(st2, True, 1 / 60))
        st3 = {"value": 1.0, "exhausted": True}
        self.assertFalse(step(st3, True, 1 / 60))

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
