"""Pass 43 round 07: FootDust.puff refuses non-finite position components before CFrame.new. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round07Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/FootDust.luau')
        start = p.index('local function puff(at: Vector3')
        end = p.index('local function finitePosition', start)
        fn = p[start:end]
        self.assertIn('if typeof(at) ~= "Vector3" and type(at) ~= "table" then return end', fn)
        self.assertIn('if ax ~= ax or ay ~= ay or az ~= az or math.abs(ax) == math.huge or math.abs(ay) == math.huge or math.abs(az) == math.huge then return end', fn)
        self.assertIn('host.CFrame = CFrame.new(Vector3.new(ax, ay, az))', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/FootDust.luau').read_bytes(), (MAP / 'Client/FootDust.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
