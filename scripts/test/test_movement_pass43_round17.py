"""Pass 43 round 17: MoveStride.writeLeg guards axisRight and axisForward before the anchor arithmetic. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round17Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/MoveStride.luau')
        start = p.index('local function writeLeg(entry, key: string')
        end = p.index('local function frame(dt)', start)
        fn = p[start:end]
        self.assertIn('if type(axisRight) ~= "number" and type(axisRight) ~= "string" then axisRight = 0 end; if type(axisForward) ~= "number" and type(axisForward) ~= "string" then axisForward = 1 end; axisRight = tonumber(axisRight) or 0; if axisRight ~= axisRight or math.abs(axisRight) == math.huge then axisRight = 0 end; axisForward = tonumber(axisForward) or 1; if axisForward ~= axisForward or math.abs(axisForward) == math.huge then axisForward = 1 end', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/MoveStride.luau').read_bytes(), (MAP / 'Client/MoveStride.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
