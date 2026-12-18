"""MoveFeel.armFrame sanitizes a non-number, NaN or infinite horizontal speed before the sprint arm gate (TEST ONLY). New in pass 29: pass 26 round 05 guarded arm weight and pass 28 round 06 guarded Health, not the speed read. (TEST ONLY)."""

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


class MovementPass29Round13Test(unittest.TestCase):
    def test_arm_frame_sanitizes_speed(self) -> None:
        s = code(SRC / "client" / "MoveFeel.luau")
        start = s.index("local function armFrame")
        end = s.index("RunService:BindToRenderStep", start)
        fn = s[start:end]
        guard = 'local speed = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude; if type(speed) ~= "number" or speed ~= speed or math.abs(speed) == math.huge then speed = 0 end'
        self.assertIn(guard, fn)
        self.assertIn("if speed >= ARMS.minSpeed and", fn)

        def target(speed, sprint=True):
            if not isinstance(speed, (int, float)) or speed != speed or abs(speed) == math.inf:
                speed = 0.0
            return 1 if sprint and speed >= 19.5 else 0

        self.assertEqual(0, target(math.inf))
        self.assertEqual(0, target(float("nan")))
        self.assertEqual(0, target("bad"))
        self.assertEqual(1, target(26.0))
        self.assertEqual(0, target(18.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/MoveFeel.luau").read_bytes(),
            (MAP / "Client/MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
