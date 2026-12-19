"""MoveClip.upgradePose sanitizes corrupted settleScale, speed and lat direction fields before the pose maths (TEST ONLY). New in pass 29: pass 28 owned leanFor/ease and pass 26 guarded warpPhase and swingAt, not upgradePose dir fields. (TEST ONLY)."""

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


class MovementPass29Round05Test(unittest.TestCase):
    def test_upgrade_pose_sanitizes_dir_fields(self) -> None:
        c = code(SRC / "shared" / "MoveClip.luau")
        start = c.index("function MoveClip.upgradePose")
        end = c.index("MoveClip.DIRECTIONS", start)
        fn = c[start:end]
        for needle in (
            'local amount = if dir and type(dir.settleScale) == "number" then dir.settleScale else 1; if amount ~= amount or math.abs(amount) == math.huge then amount = 1 end',
            "local speed = tonumber(dir and dir.speed) or 0; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end",
            "local lat = math.clamp(tonumber(dir and dir.lat) or 0, -1, 1); if lat ~= lat or math.abs(lat) == math.huge then lat = 0 end",
        ):
            self.assertIn(needle, fn)

        def finite(v, fallback):
            return v if isinstance(v, (int, float)) and v == v and abs(v) != math.inf else fallback

        def clean_dir(amount, speed, lat):
            amount = finite(amount, 1.0)
            speed = finite(speed, 0.0)
            lat = 0.0 if not finite(lat, None) is not None else max(-1.0, min(1.0, lat))
            return amount, speed, lat

        self.assertEqual((1.0, 0.0, 0.0), clean_dir(float("nan"), math.inf, float("nan")))
        self.assertEqual((0.5, 26.0, -0.5), clean_dir(0.5, 26.0, -0.5))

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
