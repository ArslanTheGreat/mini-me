"""Pass 43 round 03: Locomotion.pick sanitizes WalkSpeed before the sprint comparison. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round03Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/Locomotion.luau')
        start = p.index('local function pick(): string')
        end = p.index('local function watch(char)', start)
        fn = p[start:end]
        self.assertIn('local walkSpeedNow = humanoid.WalkSpeed; if type(walkSpeedNow) ~= "number" and type(walkSpeedNow) ~= "string" then walkSpeedNow = 0 end; walkSpeedNow = tonumber(walkSpeedNow) or 0; if walkSpeedNow ~= walkSpeedNow or math.abs(walkSpeedNow) == math.huge then walkSpeedNow = 0 end', fn)
        self.assertIn('or walkSpeedNow >= ((Config.sprintSpeed or 26) - 1)', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/Locomotion.luau').read_bytes(), (MAP / 'Client/Locomotion.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
