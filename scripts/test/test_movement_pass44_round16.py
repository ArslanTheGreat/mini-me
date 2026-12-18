"""SprintWind.pointOffset returns zero for a non-table ring. New in pass 44: no earlier pass guarded pointOffset ring operands."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round16Test(unittest.TestCase):

    def test_point_offset_requires_table_ring(self) -> None:
        s = code(SRC / "client/SprintWind.luau")
        fn = s[s.index("local function pointOffset"):s.index("local function isSidePoint")]
        guard = 'if type(ring) ~= "table" then return Vector3.zero end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if point == "Front" then'))
        def offset(ring):
            if not isinstance(ring, dict):
                return (0, 0, 0)
            return (0, ring.get("height", 0), -ring.get("front", 0))
        self.assertEqual((0, 0, 0), offset("bad"))
        self.assertEqual((0, 0, 0), offset(None))
        self.assertEqual((0, 1.45, -0.42), offset({"height": 1.45, "front": 0.42}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/SprintWind.luau").read_bytes(), (MAP / "Client/SprintWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
