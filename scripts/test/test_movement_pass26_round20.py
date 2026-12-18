"""Movement audit pass 26 round 20: PlayerMoves.sprintAllowed rejects non-finite camera look and dot (TEST ONLY).

New in pass 26: the no-backward-sprint check now treats a non-finite or huge camera LookVector
component and a non-finite facing dot as no camera reference, allowing sprint instead of
blocking it, while BACKWARD_DOT stays -0.2. Pass 25 round 20 guarded stale jump intent on the
stepSprint early guards; sprintAllowed itself had no guard.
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


class MovementPass26Round20Test(unittest.TestCase):
    def test_sprint_allowed_rejects_nonfinite_look_and_dot(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        start = m.index("local function sprintAllowed(hum)")
        end = m.index("local function burstSpeed", start)
        fn = m[start:end]
        self.assertIn("local lx, lz = look.X, look.Z", fn)
        self.assertIn("local flat = Vector3.new(look.X, 0, look.Z)", fn)
        self.assertIn("if lx ~= lx or lz ~= lz or math.abs(lx) == math.huge or math.abs(lz) == math.huge then", fn)
        self.assertIn("if flat.Magnitude < 0.001 then", fn)
        self.assertIn("if flatMag ~= flatMag or flatMag == math.huge then", fn)
        self.assertIn("local md = hum.MoveDirection", fn)
        self.assertIn("if md.X ~= md.X or md.Z ~= md.Z or math.abs(md.X) == math.huge or math.abs(md.Z) == math.huge then", fn)
        self.assertIn("return hum.MoveDirection:Dot(flat.Unit) > BACKWARD_DOT", fn)

        def allowed(look_x, look_z, move_x, move_z):
            def finite(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not (finite(look_x) and finite(look_z)):
                return True
            mag = math.hypot(look_x, look_z)
            if mag < 0.001 or mag != mag or mag == math.inf:
                return True
            dot = move_x * (look_x / mag) + move_z * (look_z / mag)
            if dot != dot or abs(dot) == math.inf:
                return True
            return dot > -0.2

        self.assertTrue(allowed(float("nan"), 0.0, 0.0, 1.0))
        self.assertTrue(allowed(0.0, math.inf, 0.0, 1.0))
        self.assertFalse(allowed(0.0, -1.0, 0.0, 1.0))
        self.assertTrue(allowed(0.0, -1.0, 0.0, -1.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "PlayerMoves.luau").read_bytes(),
            (MAP / "Client" / "PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
