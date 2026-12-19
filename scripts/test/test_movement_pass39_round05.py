"""Parkour.unit ignores a non-table move instead of indexing a number. New in pass 39: pass 31 scaled huge finite components, not a non-table move passed through Parkour.step input.move. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round05Test(unittest.TestCase):

    def test_unit_ignores_non_table_move(self) -> None:
        s = code(SRC / "shared/Parkour.luau")
        fn = s[s.index("local function unit(move)"):s.index("local function clampSpeed")]
        guard = 'if type(move) ~= "table" then move = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local rx, rz = move and move.x, move and move.z"))
        def unit(move):
            if not isinstance(move, dict):
                move = None
            rx = move.get("x") if move else None
            rz = move.get("z") if move else None
            return rx, rz
        self.assertEqual((None, None), unit(5))
        self.assertEqual((None, None), unit("bad"))
        self.assertEqual((0, -1), unit({"x": 0, "z": -1}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
