"""Pass 42 round 17: MoveFeel.armFrame dt treats table or boolean operands safely before tonumber or arithmetic. New in pass 42: not covered by passes 1-41. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass42Round17Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / "client/MoveFeel.luau")
        start = p.index('local function armFrame')
        end = p.index('RunService:BindToRenderStep("HG_RunArms"', start)
        fn = p[start:end]
        self.assertIn('if type(dt) ~= "number" and type(dt) ~= "string" then dt = nil end; local stepDt = tonumber(dt) or 1 / 60; if stepDt ~= stepDt or math.abs(stepDt) == math.huge or stepDt < 0 then stepDt = 1 / 60 end', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveFeel.luau").read_bytes(), (MAP / "Client/MoveFeel.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
