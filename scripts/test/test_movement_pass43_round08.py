"""Pass 43 round 08: StancePoseRunner.applyPose guards row.torsoPitch before math.rad. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round08Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/StancePoseRunner.luau')
        start = p.index('local function applyPose(entry, key, row)')
        end = p.index('local function readStance(character)', start)
        fn = p[start:end]
        self.assertIn('if type(row.torsoPitch) ~= "number" and type(row.torsoPitch) ~= "string" then row.torsoPitch = 0 end; row.torsoPitch = tonumber(row.torsoPitch) or 0; if row.torsoPitch ~= row.torsoPitch or math.abs(row.torsoPitch) == math.huge then row.torsoPitch = 0 end; joints.root.C0 = pivotRotate(joints.root, base.root, -math.rad(row.torsoPitch))', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/StancePoseRunner.luau').read_bytes(), (MAP / 'Client/StancePoseRunner.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
