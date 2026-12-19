"""SprintStamina.seconds sanitizes a non-table state and a non-finite stored value before converting to seconds (TEST ONLY). New in pass 29: pass 20 was superseded and pass 26 round 15 guarded only the PlayerMoves read. (TEST ONLY)."""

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


class MovementPass29Round10Test(unittest.TestCase):
    def test_seconds_sanitizes_value(self) -> None:
        s = code(SRC / "shared" / "SprintStamina.luau")
        sec = s[s.index("function SprintStamina.seconds"):]
        sec = sec[:sec.index("return SprintStamina")]
        guard = 'local v = if type(state) == "table" then tonumber(state.value) or 0 else 0; if v ~= v or math.abs(v) == math.huge then v = 0 end; return v * SprintStamina.CONFIG.sprintSeconds'
        self.assertIn(guard, sec)

        def seconds(state):
            v = 0.0
            if isinstance(state, dict):
                raw = state.get("value")
                v = raw if isinstance(raw, (int, float)) else 0.0
            if v != v or abs(v) == math.inf:
                v = 0.0
            return v * 8.0

        self.assertEqual(0.0, seconds({"value": float("nan")}))
        self.assertEqual(0.0, seconds({"value": math.inf}))
        self.assertEqual(0.0, seconds({"value": "bad"}))
        self.assertEqual(0.0, seconds(5))
        self.assertEqual(4.0, seconds({"value": 0.5}))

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
