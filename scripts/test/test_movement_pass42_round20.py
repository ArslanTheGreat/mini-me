"""Pass 42 round 20: FootIK.step stored Weight treats table or boolean operands safely before tonumber or arithmetic. New in pass 42: not covered by passes 1-41. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass42Round20Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / "client/FootIK.luau")
        start = p.index('function FootIK.step(')
        end = p.index('function FootIK.start(', start)
        fn = p[start:end]
        self.assertIn('if type(state[leg.name .. "Weight"]) ~= "number" and type(state[leg.name .. "Weight"]) ~= "string" then state[leg.name .. "Weight"] = 0 end; local weightNow = tonumber(state[leg.name .. "Weight"]) or 0; if weightNow ~= weightNow or math.abs(weightNow) == math.huge then weightNow = 0 end; state[leg.name .. "Weight"] = weightNow', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootIK.luau").read_bytes(), (MAP / "Client/FootIK.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
