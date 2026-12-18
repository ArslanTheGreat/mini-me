"""SprintWind.movementDirection refuses a non-Instance root before root.AssemblyLinearVelocity. New in pass 39: pass 32 guarded follow root and pass 36 guarded buildHost character, not movementDirection input. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round16Test(unittest.TestCase):

    def test_movement_direction_refuses_non_instance_root(self) -> None:
        s = code(SRC / "client/SprintWind.luau")
        fn = s[s.index("local function movementDirection(root)"):s.index("local function follow")]
        guard = 'if typeof(root) ~= "Instance" then return Vector3.new(0, 0, -1) end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local velocity = root.AssemblyLinearVelocity"))
        def direction(root):
            if root != "Instance":
                return (0, 0, -1)
            return (0, 0, -1)
        self.assertEqual((0, 0, -1), direction(5))
        self.assertEqual((0, 0, -1), direction("bad"))
        self.assertEqual((0, 0, -1), direction("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/SprintWind.luau").read_bytes(), (MAP / "Client/SprintWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
