"""Pass 43 round 12: StancePoseRunner.pivotRotate guards the angle before CFrame.Angles. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round12Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/StancePoseRunner.luau')
        start = p.index('local function pivotRotate(joint, base, angle: number)')
        end = p.index('local function applyPose(entry, key, row)', start)
        fn = p[start:end]
        self.assertIn('if type(angle) ~= "number" and type(angle) ~= "string" then angle = 0 end; angle = tonumber(angle) or 0; if angle ~= angle or math.abs(angle) == math.huge then angle = 0 end; local pivot = base.Position', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/StancePoseRunner.luau').read_bytes(), (MAP / 'Client/StancePoseRunner.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
