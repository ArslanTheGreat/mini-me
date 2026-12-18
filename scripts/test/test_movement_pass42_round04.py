"""Pass 42 round 04: SprintStamina.step stored value treats table or boolean operands safely before tonumber or arithmetic. New in pass 42: not covered by passes 1-41. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass42Round04Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / "shared/SprintStamina.luau")
        start = p.index('function SprintStamina.step')
        end = p.index('function SprintStamina.spend', start)
        fn = p[start:end]
        self.assertIn('if type(state.value) ~= "number" and type(state.value) ~= "string" then state.value = 0 end; state.value = tonumber(state.value) or 0; if state.value ~= state.value or math.abs(state.value) == math.huge then state.value = 0 end; if state.value < 0 then state.value = 0 end', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/SprintStamina.luau").read_bytes(), (MAP / "Shared/SprintStamina.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
