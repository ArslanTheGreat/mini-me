"""FootDust.showCrater rejects a non-vector position or normal before reading X, Y and Z. New in pass 32: pass 26 round 16 guarded non-finite position and normal components, not a number or string; position.X errored before the component check. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass32Round18Test(unittest.TestCase):
    def test_show_crater_guards_non_vector_position_and_normal(self) -> None:
        d = code(SRC / "client/FootDust.luau")
        start = d.index("local function showCrater")
        end = d.index("local function landed", start)
        fn = d[start:end]
        guard = 'if (type(position) ~= "userdata" and type(position) ~= "table") or (type(normal) ~= "userdata" and type(normal) ~= "table") then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("if not build() or not position or not normal then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local px, py, pz = position.X, position.Y, position.Z"))

        def accept(position, normal):
            if (not isinstance(position, (list, tuple, dict))) or (not isinstance(normal, (list, tuple, dict))):
                return False
            return True

        self.assertFalse(accept(5, "normal"))
        self.assertFalse(accept("pos", {"X": 0, "Y": 1, "Z": 0}))
        self.assertTrue(accept({"X": 0, "Y": 0, "Z": 0}, {"X": 0, "Y": 1, "Z": 0}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootDust.luau").read_bytes(),
            (MAP / "Client/FootDust.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
