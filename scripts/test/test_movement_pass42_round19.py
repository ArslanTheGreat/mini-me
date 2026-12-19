"""Pass 42 round 19: MovePoseRunner.tick HG_DoubleJumpAt treats table or boolean operands safely before tonumber or arithmetic. New in pass 42: not covered by passes 1-41. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass42Round19Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / "client/MovePoseRunner.luau")
        start = p.index('function MovePoseRunner.tick')
        end = p.index('function MovePoseRunner.clearTracks', start)
        fn = p[start:end]
        self.assertIn('local rawDouble = runner.character:GetAttribute("HG_DoubleJumpAt"); if type(rawDouble) ~= "number" and type(rawDouble) ~= "string" then rawDouble = 0 end; local doubleAt = tonumber(rawDouble) or 0; if doubleAt ~= doubleAt or math.abs(doubleAt) == math.huge or doubleAt < 0 then doubleAt = 0 end', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MovePoseRunner.luau").read_bytes(), (MAP / "Client/MovePoseRunner.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
