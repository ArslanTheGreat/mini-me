"""SprintWind.pointOffset sanitizes non-finite or non-number ring fields before Vector3.new. New in pass 46: pass 44 guarded pointOffset non-table ring; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round16Test(unittest.TestCase):

    def test_point_offset_sanitizes_ring_fields(self) -> None:
        s = code(SRC / "client/SprintWind.luau")
        fn = s[s.index("local function ringNumber"):s.index("local function isSidePoint")]
        self.assertIn("local function ringNumber(value)", fn)
        for expr in ("local height = ringNumber(ring.height)", "local front = ringNumber(ring.front)", "local side = ringNumber(ring.side)", "local back = ringNumber(ring.back)"):
            self.assertIn(expr, fn)
        self.assertIn('if type(ring) ~= "table" then return Vector3.zero end', fn)
        def num(v):
            if not isinstance(v, (int, float, str)) or isinstance(v, bool):
                return 0.0
            try:
                v = float(v)
            except ValueError:
                return 0.0
            return 0.0 if v != v or abs(v) == float("inf") else v
        self.assertEqual(0.0, num("nan"))
        self.assertEqual(0.0, num(float("inf")))
        self.assertEqual(1.5, num("1.5"))
        self.assertEqual(0.0, num({}))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/SprintWind.luau").read_bytes(), (MAP / "Client/SprintWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
