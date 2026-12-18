"""SprintWind.pointEmission treats a non-table ring as an empty table before reading frontEmit. New in pass 46: pass 44 guarded isSidePoint non-string; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round17Test(unittest.TestCase):

    def test_point_emission_requires_table_ring(self) -> None:
        s = code(SRC / "client/SprintWind.luau")
        fn = s[s.index("local function pointEmission"):s.index("local function pointStyle")]
        guard = 'if type(ring) ~= "table" then ring = {} end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if point == "Left"'))
        self.assertLess(fn.index(guard), fn.index("ring.frontEmit"))
        def front_emit(ring):
            if not isinstance(ring, dict):
                ring = {}
            return ring.get("frontEmit") == "Right"
        self.assertFalse(front_emit("bad"))
        self.assertFalse(front_emit(None))
        self.assertTrue(front_emit({"frontEmit": "Right"}))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/SprintWind.luau").read_bytes(), (MAP / "Client/SprintWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
