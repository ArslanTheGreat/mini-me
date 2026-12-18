"""StancePoseRunner.applyPose sanitizes a corrupted live HipHeight before the target compare. New in pass 34: pass 27 round 06 guarded publish's HipHeight fallback and pass 33 did not touch applyPose; a non-number live HipHeight errored on the subtraction. (TEST ONLY)."""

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


class MovementPass34Round05Test(unittest.TestCase):
    def test_apply_pose_guards_live_hip_height(self) -> None:
        s = code(SRC / "client/StancePoseRunner.luau")
        apply = s[s.index("local function applyPose(entry, key, row)"):s.index("local function readStance(character): string")]
        self.assertIn("local liveHip = entry.humanoid.HipHeight", apply)
        self.assertIn(
            'if type(liveHip) ~= "number" or liveHip ~= liveHip or math.abs(liveHip) == math.huge or math.abs(liveHip - targetHip) > 0.0001 then',
            apply,
        )
        self.assertIn("entry.humanoid.HipHeight = targetHip", apply)

        def apply_hip(live, target):
            if not isinstance(live, (int, float)) or live != live or abs(live) == math.inf or abs(live - target) > 0.0001:
                return target
            return live

        self.assertEqual(2.0, apply_hip("bad", 2.0))
        self.assertEqual(2.0, apply_hip(float("nan"), 2.0))
        self.assertEqual(2.0, apply_hip(math.inf, 2.0))
        self.assertEqual(2.0, apply_hip(3.0, 2.0))
        self.assertEqual(2.0, apply_hip(2.0, 2.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/StancePoseRunner.luau").read_bytes(),
            (MAP / "Client/StancePoseRunner.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
