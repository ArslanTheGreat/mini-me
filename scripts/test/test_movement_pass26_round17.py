"""Movement audit pass 26 round 17: MovePoseRunner.flatYaw rejects non-finite camera vectors (TEST ONLY).

New in pass 26: the vertical-camera flat yaw helper now returns the fallback when the camera
UpVector X/Z or LookVector Y is NaN or infinite, so a bad camera cannot feed atan a NaN heading.
The edit is one line inside flatYaw; the file stays 735 lines with pins 193/194 and 535/536.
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


class MovementPass26Round17Test(unittest.TestCase):
    def test_flat_yaw_rejects_nonfinite_camera_vectors_and_pins_hold(self) -> None:
        raw = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8")
        lines = raw.splitlines()
        self.assertEqual(735, len(lines))
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", lines[193].strip())
        self.assertEqual("MovePoseRunner.turn(runner, moveX, moveZ, dt)", lines[534].strip())
        self.assertEqual("MovePoseRunner.walkReverse(runner)", lines[535].strip())
        r = code(SRC / "client" / "MovePoseRunner.luau")
        start = r.index("function MovePoseRunner.flatYaw")
        end = r.index("return MovePoseRunner", start)
        fn = r[start:end]
        guard = "if up.X ~= up.X or up.Z ~= up.Z or look.Y ~= look.Y or math.abs(up.X) == math.huge or math.abs(up.Z) == math.huge or math.abs(look.Y) == math.huge then return fallback end"
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("math.atan("))

        def flat_yaw(up_x, up_z, look_y, fallback=0.0):
            def finite(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not (finite(up_x) and finite(up_z) and finite(look_y)):
                return fallback
            if abs(up_x) + abs(up_z) <= 0.001:
                return fallback
            flip = -1 if look_y > 0 else 1
            ax, az = -up_x * flip, -up_z * flip
            if az > 0:
                return math.degrees(math.atan(ax / az))
            if az < 0:
                return math.degrees(math.atan(ax / az) + (math.pi if ax >= 0 else -math.pi))
            return 90.0 if ax > 0 else (-90.0 if ax < 0 else 0.0)

        self.assertEqual(12.0, flat_yaw(float("nan"), 0.0, -1.0, 12.0))
        self.assertEqual(12.0, flat_yaw(0.0, math.inf, -1.0, 12.0))
        self.assertEqual(12.0, flat_yaw(0.0, 1.0, float("nan"), 12.0))
        self.assertAlmostEqual(-45.0, flat_yaw(1.0, -1.0, -1.0), places=6)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "MovePoseRunner.luau").read_bytes(),
            (MAP / "Client" / "MovePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
