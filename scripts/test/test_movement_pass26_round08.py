"""Movement audit pass 26 round 08: StancePoseRunner.capture rejects a non-finite HipHeight (TEST ONLY).

New in pass 26: the stance pose capture now refuses a body whose Humanoid HipHeight is not a
finite number, so a NaN or infinite HipHeight cannot become baseHipHeight and reach
applyPose's crouch and prone target. Pass 20 round 13 guarded joint C0 values only.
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


class MovementPass26Round08Test(unittest.TestCase):
    def test_capture_rejects_nonfinite_hip_height(self) -> None:
        s = code(SRC / "client" / "StancePoseRunner.luau")
        start = s.index("local function capture(character)")
        end = s.index("local function restorePose", start)
        fn = s[start:end]
        guard = 'if type(humanoid.HipHeight) ~= "number" or humanoid.HipHeight ~= humanoid.HipHeight or math.abs(humanoid.HipHeight) == math.huge then'
        self.assertIn(guard, fn)
        self.assertIn("return nil", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("baseHipHeight = humanoid.HipHeight"))

        def capture_hip(height):
            if not isinstance(height, (int, float)) or height != height or abs(height) == math.inf:
                return None
            return height

        self.assertIsNone(capture_hip(float("nan")))
        self.assertIsNone(capture_hip(math.inf))
        self.assertIsNone(capture_hip("5"))
        self.assertEqual(5.0, capture_hip(5.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "StancePoseRunner.luau").read_bytes(),
            (MAP / "Client" / "StancePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
