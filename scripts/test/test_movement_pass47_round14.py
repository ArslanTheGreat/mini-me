"""Movement audit pass 47 round 14: PlayerMoves vault direction falls back from a non-table plan.dir (TEST ONLY).

New in pass 14: The vault start takes plan.dir or obstacle dir, but only checks type after; a non-table truthy plan.dir reaches math.abs(dir.x) and errors.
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


class MovementPass47Round14Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/PlayerMoves.luau')
        start = p.index('local function stepSprint(dt)')
        end = p.index('local function press(on)', start)
        fn = p[start:end]
        guard = 'if type(dir) ~= "table" then dir = { x = 0, z = -1 } end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if type(plan.vaultHeight) ~= \"number\" and type(plan.vaultHeight) ~= \"string\" then plan.vaultHeight = nil end"))
        def clean(plan_dir):
            if isinstance(plan_dir, dict):
                return plan_dir
            return {"x": 0, "z": -1}
        self.assertEqual({"x": 0, "z": -1}, clean("bad"))
        self.assertEqual({"x": 1, "z": 0}, clean({"x": 1, "z": 0}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/PlayerMoves.luau').read_bytes(), (MAP / 'Client/PlayerMoves.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
