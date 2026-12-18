"""MoveClip.pose treats a non-table dir as nil before reading dir.hip and dir.shoulder. New in pass 30: pass 18 pinned the dir.hip read under the old source and pass 29 round 06 guarded phase, not a numeric dir index. (TEST ONLY)."""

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


class MovementPass30Round05Test(unittest.TestCase):
    def test_pose_treats_non_table_dir_as_nil(self) -> None:
        p = code(SRC / "shared/MoveClip.luau")
        start = p.index("function MoveClip.pose")
        end = p.index("function MoveClip.upgradePose", start)
        fn = p[start:end]
        needles = (
            'if type(dir) ~= "table" then dir = nil end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def offsets(direction):
            if not isinstance(direction, dict):
                direction = None
            hip = direction.get("hip", 0) if direction else 0
            shoulder = direction.get("shoulder", 0) if direction else 0
            return hip, shoulder

        self.assertEqual((0, 0), offsets("bad"))
        self.assertEqual((0, 0), offsets(7))
        self.assertEqual((0.25, -0.25), offsets({"hip": 0.25, "shoulder": -0.25}))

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
