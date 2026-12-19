"""Pass 42 round 16: FootDust.step stored airTime treats table or boolean operands safely before tonumber or arithmetic. New in pass 42: not covered by passes 1-41. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass42Round16Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / "client/FootDust.luau")
        start = p.index('local function step(')
        end = p.index('local running = false', start)
        fn = p[start:end]
        self.assertIn('if type(state.airTime) ~= "number" and type(state.airTime) ~= "string" then state.airTime = 0 end; state.airTime = tonumber(state.airTime) or 0; if state.airTime ~= state.airTime or math.abs(state.airTime) == math.huge or state.airTime < 0 then state.airTime = 0 end; state.airTime += dt', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
