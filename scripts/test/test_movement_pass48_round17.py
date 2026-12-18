"""Movement audit pass 48 round 17: PlayerMoves.stepSprint requires a table parkour.dir for the vault move input (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round17Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/PlayerMoves.luau")
        fn = s[s.index("local function stepSprint(dt)"):s.index("local function press(on)")]
        fixed = "local moveInput = if currentlyVaulting and type(parkour.dir) == \"table\" then"
        self.assertIn(fixed, fn)
        self.assertLess(fn.index(fixed), fn.index("{ x = parkour.dir.x, z = parkour.dir.z }"))
        def move_input(currently_vaulting, direction):
            if currently_vaulting and isinstance(direction, dict):
                return (direction.get("x", 0), direction.get("z", 0))
            return (0, -1)
        self.assertEqual((0, -1), move_input(True, 5))
        self.assertEqual((0, -1), move_input(True, "bad"))
        self.assertEqual((1, 2), move_input(True, {"x": 1, "z": 2}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
