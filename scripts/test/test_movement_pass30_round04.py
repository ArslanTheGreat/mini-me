"""MoveClip.upgradePose treats a non-table dir as nil before reading dir.settleScale. New in pass 30: pass 29 round 05 guarded settleScale, speed and lat fields, not a numeric dir table index. (TEST ONLY)."""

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


class MovementPass30Round04Test(unittest.TestCase):
    def test_upgrade_pose_treats_non_table_dir_as_nil(self) -> None:
        p = code(SRC / "shared/MoveClip.luau")
        start = p.index("function MoveClip.upgradePose")
        end = p.index("MoveClip.DIRECTIONS =", start)
        fn = p[start:end]
        needles = (
            'if type(dir) ~= "table" then dir = nil end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def amount_of(direction):
            if not isinstance(direction, dict):
                direction = None
            amount = direction.get("settleScale", 1.0) if direction else 1.0
            if not isinstance(amount, (int, float)) or amount != amount or abs(amount) == math.inf:
                amount = 1.0
            return amount

        self.assertEqual(1.0, amount_of(5))
        self.assertEqual(1.0, amount_of(float("nan")))
        self.assertEqual(0.5, amount_of({"settleScale": 0.5}))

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
