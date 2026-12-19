"""Movement audit pass 26 round 05: MoveFeel.armFrame rejects a corrupted non-finite arm weight (TEST ONLY).

New in pass 26: the sprint arm writer now sanitizes a corrupted non-finite stored weight to 0
before the fade ease, so the added shoulder C0 cannot become NaN. Pass 24 round 16 guarded the
published values, pass 25 round 06 guarded Health and pass 20 round 09 guarded the base C0; the
stored weight itself had no guard.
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


class MovementPass26Round05Test(unittest.TestCase):
    def test_arm_frame_sanitizes_nonfinite_weight(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        start = f.index("local function armFrame(dt)")
        end = f.index("RunService:BindToRenderStep", start)
        fn = f[start:end]
        guard = 'if type(armState.weight) ~= "number" or armState.weight ~= armState.weight or math.abs(armState.weight) == math.huge then armState.weight = 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local seconds = if target > armState.weight"))
        self.assertLess(fn.index("local seconds = if target > armState.weight"), fn.index("armState.weight = MovePose.ease(armState.weight"))

        def ease_weight(weight, target, dt=1 / 60):
            weight = weight if isinstance(weight, (int, float)) and weight == weight and abs(weight) != math.inf else 0.0
            seconds = 0.12 if target > weight else 0.20
            alpha = 1 - 0.1 ** (dt / seconds)
            return weight + (target - weight) * alpha

        self.assertFalse(math.isnan(ease_weight(float("nan"), 1.0)))
        self.assertGreater(ease_weight(float("nan"), 1.0), 0.0)
        self.assertEqual(0.0, ease_weight(0.0, 0.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "MoveFeel.luau").read_bytes(),
            (MAP / "Client" / "MoveFeel.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
