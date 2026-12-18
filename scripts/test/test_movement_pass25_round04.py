"""Movement audit pass 25 round 04: MoveClip.sideAngle rejects non-finite lat and speed (TEST ONLY).

New in pass 25: the strafe hip-side angle now returns 0 for a NaN or infinite lateral or
speed value instead of passing NaN into the hip Z rotation.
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


class MovementPass25Round04Test(unittest.TestCase):
    def test_side_angle_rejects_nonfinite_lat_and_speed(self) -> None:
        m = code(SRC / "shared" / "MoveClip.luau")
        start = m.index("function MoveClip.sideAngle")
        end = m.index("function MoveClip.warpPhase", start)
        fn = m[start:end]
        self.assertIn('local rawLat = tonumber(lat) or 0; if rawLat ~= rawLat or math.abs(rawLat) == math.huge then rawLat = 0 end', fn)
        self.assertIn('local rawSpeed = tonumber(speed) or 0; if rawSpeed ~= rawSpeed or math.abs(rawSpeed) == math.huge then rawSpeed = 0 end', fn)
        self.assertIn("local l = math.clamp(rawLat, -1, 1)", fn)
        self.assertIn("local q = math.clamp(rawSpeed / cfg.sideSpeed, 0, 1)", fn)

        def side_angle(lat, speed):
            raw_lat = lat if isinstance(lat, (int, float)) else 0
            if raw_lat != raw_lat or abs(raw_lat) == math.inf:
                raw_lat = 0
            raw_speed = speed if isinstance(speed, (int, float)) else 0
            if raw_speed != raw_speed or abs(raw_speed) == math.inf:
                raw_speed = 0
            l = max(-1, min(1, raw_lat))
            q = max(0, min(1, raw_speed / 26))
            return 18 * l * q

        self.assertEqual(0, side_angle(float("nan"), 26))
        self.assertEqual(0, side_angle(1, float("nan")))
        self.assertEqual(0, side_angle(math.inf, 26))
        self.assertEqual(18, side_angle(1, 26))
        self.assertAlmostEqual(-12.4615, side_angle(-1, 18), places=3)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared" / "MoveClip.luau").read_bytes(),
            (MAP / "Shared" / "MoveClip.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
