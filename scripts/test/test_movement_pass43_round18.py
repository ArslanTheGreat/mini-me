"""Pass 43 round 18: SprintWind.movementDirection guards velocity X and Z types before the magnitude check. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round18Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/SprintWind.luau')
        start = p.index('local function movementDirection(root)')
        end = p.index('local function follow()', start)
        fn = p[start:end]
        self.assertIn('if type(vx) ~= "number" and type(vx) ~= "string" then vx = 0 end; if type(vz) ~= "number" and type(vz) ~= "string" then vz = 0 end; vx, vz = tonumber(vx) or 0, tonumber(vz) or 0', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/SprintWind.luau').read_bytes(), (MAP / 'Client/SprintWind.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
