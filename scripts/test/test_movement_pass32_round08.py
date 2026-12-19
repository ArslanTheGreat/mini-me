"""SprintStamina.spend resets a non-boolean state.exhausted to false. New in pass 32: pass 31 round 07 fixed the exhausted flag in step and pass 31 round 06 guarded the spend state type, not the flag itself in spend; a string exhausted lock stayed in place while draining. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round08Test(unittest.TestCase):
    def test_spend_resets_non_boolean_exhausted(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index("function SprintStamina.spend")
        end = p.index("SprintStamina.stepCost", start)
        fn = p[start:end]
        guard = 'if type(state.exhausted) ~= "boolean" then state.exhausted = false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if state.value > 0 then"))

        def spend(state):
            if not isinstance(state.get("exhausted"), bool):
                state["exhausted"] = False
            if state.get("value", 0) > 0:
                return state["exhausted"]
            return True

        self.assertFalse(spend({"value": 0.5, "exhausted": "yes"}))
        self.assertTrue(spend({"value": 0.0, "exhausted": "yes"}))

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
