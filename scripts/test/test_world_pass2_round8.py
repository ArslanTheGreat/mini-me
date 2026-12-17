"""World pass 2 round 8: photo sight ray must guard a target closer than 0.5 studs."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoHelper.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "PhotoHelper.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class PhotoSightCloseTargetTest(unittest.TestCase):
    def test_sight_ray_requires_more_than_half_a_stud(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local toTarget = tp - camPos")
            end = src.index("local sight =", start)
            block = src[start:end]
            self.assertIn("local dist = toTarget.Magnitude", block, path)
            self.assertIn("local ray = if dist > 0.5 then workspace:Raycast(camPos, toTarget.Unit * (dist - 0.5), params) else nil", block, path)
            self.assertNotIn("local ray = workspace:Raycast(camPos, toTarget.Unit * (dist - 0.5), params)", block, path)
            self.assertIn('dist <= 0.5 and "too close to sight" or "clear sight"', src, path)

    def test_both_copies_match_for_the_guard(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
