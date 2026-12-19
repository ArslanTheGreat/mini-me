"""Movement audit pass 47 round 10: Locomotion.pick requires a BasePart root (TEST ONLY).

New in pass 10: Locomotion.pick checks humanoid and reads root velocity without a BasePart check; a Folder in the root slot errors on AssemblyLinearVelocity before returning walk or run.
"""

from __future__ import annotations

import math
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass47Round10Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/Locomotion.luau')
        start = p.index('local function pick(): string')
        end = p.index('local function watch(char)', start)
        fn = p[start:end]
        guard = 'if not root or not root:IsA("BasePart") then return "idle" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local velMag = root.AssemblyLinearVelocity.Magnitude"))
        def pick(root_ok, move_mag):
            if root_ok is False:
                return "idle"
            return "walk" if move_mag > 0.1 else "idle"
        self.assertEqual("idle", pick(False, 2.0))
        self.assertEqual("walk", pick(True, 2.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/Locomotion.luau').read_bytes(), (MAP / 'Client/Locomotion.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
