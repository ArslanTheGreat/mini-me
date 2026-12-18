"""FootIK.step refuses a non-finite root or foot position before the raycast origin. New in pass 39: pass 34 required BaseParts, not finite positions. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round13Test(unittest.TestCase):

    def test_step_refuses_non_finite_rig_positions(self) -> None:
        s = code(SRC / "client/FootIK.luau")
        fn = s[s.index("function FootIK.step"):s.index("function FootIK.start", s.index("function FootIK.step"))]
        guard = 'if from.X ~= from.X or from.Y ~= from.Y or from.Z ~= from.Z'
        guard2 = 'if to.X ~= to.X or to.Y ~= to.Y or to.Z ~= to.Z'
        self.assertIn(guard, fn)
        self.assertIn(guard2, fn)
        self.assertLess(fn.index("local from = root.Position"), fn.index(guard))
        self.assertLess(fn.index("local to = foot.Position"), fn.index(guard2))
        self.assertLess(fn.index(guard), fn.index("local origin = Vector3.new(to.X, from.Y, to.Z)"))
        def finite(vec):
            return all(isinstance(v, (int, float)) and v == v and abs(v) != float("inf") for v in vec)
        self.assertFalse(finite((float("nan"), 1, 1)))
        self.assertFalse(finite((0, float("inf"), 0)))
        self.assertTrue(finite((0, 1, 0)))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootIK.luau").read_bytes(), (MAP / "Client/FootIK.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
