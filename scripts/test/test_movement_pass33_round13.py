"""SprintStamina.seconds clears a table, boolean or table-valued state.value before the tonumber read. New in pass 33: pass 29 round 10 guarded non-finite numbers, not a table state.value passed to tonumber. (TEST ONLY)."""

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


class MovementPass33Round13Test(unittest.TestCase):
    def test_seconds_guards_value_type(self) -> None:
        s = code(SRC / "shared/SprintStamina.luau")
        sec = s[s.index("function SprintStamina.seconds"):]
        sec = sec[:sec.index("return SprintStamina")]
        guard = 'if type(state) == "table" and type(state.value) ~= "number" and type(state.value) ~= "string" then state.value = 0 end'
        self.assertIn(guard, sec)
        self.assertLess(sec.index(guard), sec.index("local v = if type(state) == \"table\" then tonumber(state.value) or 0 else 0"))

        def seconds(state):
            if isinstance(state, dict) and (isinstance(state.get("value"), bool) or not isinstance(state.get("value"), (int, float, str))):
                state["value"] = 0
            v = 0.0
            if isinstance(state, dict):
                raw = state.get("value")
                if isinstance(raw, (int, float, str)) and not isinstance(raw, bool):
                    try:
                        v = float(raw)
                    except ValueError:
                        v = 0.0
            if v != v or abs(v) == math.inf:
                v = 0.0
            return v * 8.0

        self.assertEqual(0.0, seconds({"value": {}}))
        self.assertEqual(0.0, seconds({"value": True}))
        self.assertEqual(0.0, seconds({"value": "bad"}))
        self.assertEqual(4.0, seconds({"value": 0.5}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/SprintStamina.luau").read_bytes(), (MAP / "Shared/SprintStamina.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
