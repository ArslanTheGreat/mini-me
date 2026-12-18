"""Movement audit pass 48 round 19: SprintWind.movementDirection requires a BasePart root before velocity reads (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round19Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/SprintWind.luau")
        fn = s[s.index("local function movementDirection(root)"):s.index("local function follow()")]
        guard = 'if not root:IsA("BasePart") then return Vector3.new(0, 0, -1) end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if typeof(root) ~= "Instance" then return Vector3.new(0, 0, -1) end'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local velocity = root.AssemblyLinearVelocity"))
        def direction(is_instance, is_base_part):
            if not is_instance:
                return (0, 0, -1)
            if not is_base_part:
                return (0, 0, -1)
            return (1, 0, 0)
        self.assertEqual((0, 0, -1), direction(True, False))
        self.assertEqual((1, 0, 0), direction(True, True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/SprintWind.luau").read_bytes(), (MAP / "Client/SprintWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
