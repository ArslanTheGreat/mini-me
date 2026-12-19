"""Locomotion.pick clears a non-number, NaN or infinite MoveDirection or velocity magnitude to 0 before the moving compare. New in pass 30: pass 20 was superseded and pass 29 round 16 guarded Locomotion.build root type, not pick magnitudes. (TEST ONLY)."""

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


class MovementPass30Round09Test(unittest.TestCase):
    def test_pick_sanitizes_move_and_velocity_magnitude(self) -> None:
        p = code(SRC / "client/Locomotion.luau")
        start = p.index("local function pick")
        end = p.index("local function watch", start)
        fn = p[start:end]
        needles = (
            'local moveMag = humanoid.MoveDirection.Magnitude; if type(moveMag) ~= "number" or moveMag ~= moveMag or math.abs(moveMag) == math.huge then moveMag = 0 end',
            'local velMag = root.AssemblyLinearVelocity.Magnitude; if type(velMag) ~= "number" or velMag ~= velMag or math.abs(velMag) == math.huge then velMag = 0 end',
            'if moveMag > 0.1 or velMag > MOVE_SPEED then',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def pick(move_mag, vel_mag, sprint=False):
            m = move_mag if isinstance(move_mag, (int, float)) and move_mag == move_mag and abs(move_mag) != math.inf else 0.0
            v = vel_mag if isinstance(vel_mag, (int, float)) and vel_mag == vel_mag and abs(vel_mag) != math.inf else 0.0
            if m > 0.1 or v > 1.5:
                return "run" if sprint else "walk"
            return "idle"

        self.assertEqual("idle", pick(math.inf, math.inf))
        self.assertEqual("idle", pick(float("nan"), "bad"))
        self.assertEqual("walk", pick(1.0, 0.0))
        self.assertEqual("run", pick(0.0, 18.0, True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/Locomotion.luau").read_bytes(),
            (MAP / "Client/Locomotion.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
