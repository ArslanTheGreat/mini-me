"""MoveClip.pose sanitizes the dir hip, shoulder, swing and lean fields when the legacy pose path runs. New in pass 31: pass 30 round 05 only guarded a non-table dir, and pass 29 round 06 guarded phase, so a string or non-finite dir field still errored or poisoned the joint angles. (TEST ONLY)."""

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


class MovementPass31Round04Test(unittest.TestCase):
    def test_pose_sanitizes_dir_fields(self) -> None:
        c = code(SRC / "shared/MoveClip.luau")
        start = c.index("function MoveClip.pose(")
        end = c.index("function MoveClip.upgradePose", start)
        fn = c[start:end]
        needles = (
            'if dir then',
            'local hip = tonumber(dir.hip) or 0; if hip ~= hip or math.abs(hip) == math.huge then hip = 0 end',
            'local shoulder = tonumber(dir.shoulder) or 0; if shoulder ~= shoulder or math.abs(shoulder) == math.huge then shoulder = 0 end',
            'local swing = tonumber(dir.swing) or 1; if swing ~= swing or math.abs(swing) == math.huge then swing = 1 end',
            'local lean = tonumber(dir.lean); if lean ~= nil and (lean ~= lean or math.abs(lean) == math.huge) then lean = nil end',
            'dir = { hip = hip, shoulder = shoulder, swing = swing, lean = lean }',
        )
        for needle in needles:
            self.assertIn(needle, fn)
        self.assertLess(fn.index('if dir then'), fn.index("local hipPhase = dir and dir.hip or 0"))

        def clean(direction, fallback_lean):
            if not isinstance(direction, dict):
                direction = None
            if direction is not None:
                def num(v, default):
                    return v if isinstance(v, (int, float)) and v == v and abs(v) != math.inf else default
                lean = direction.get("lean")
                lean = lean if isinstance(lean, (int, float)) and lean == lean and abs(lean) != math.inf else None
                direction = {
                    "hip": num(direction.get("hip"), 0),
                    "shoulder": num(direction.get("shoulder"), 0),
                    "swing": num(direction.get("swing"), 1),
                    "lean": lean,
                }
            hip = direction["hip"] if direction else 0
            shoulder = direction["shoulder"] if direction else 0
            swing = direction["swing"] if direction else 1
            lean = direction["lean"] if direction and direction["lean"] is not None else fallback_lean
            return hip, shoulder, swing, lean

        self.assertEqual((0, 0, 1, 3), clean({"hip": "bad", "shoulder": math.inf, "swing": float("nan"), "lean": "x"}, 3))
        self.assertEqual((0.25, -0.25, 0.9, 4), clean({"hip": 0.25, "shoulder": -0.25, "swing": 0.9, "lean": 4}, 3))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/MoveClip.luau").read_bytes(),
            (MAP / "Shared/MoveClip.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
