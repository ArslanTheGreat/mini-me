"""Movement audit pass 1 round 17: proof camera floor miss falls back to target height, not target + 6.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PHOTO = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoHelper.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round17Test(unittest.TestCase):
    def test_floor_miss_uses_target_y_fallback(self) -> None:
        code = strip_comments(PHOTO.read_text(encoding="utf-8"))
        floor = code[code.index("local function floorUnder"):code.index("local function releaseCamera")]
        self.assertIn("local function floorUnder(x, z, fromY, fallbackY)", floor)
        self.assertIn("return hit and hit.Position.Y or (fallbackY or fromY)", floor)
        shoot = code[code.index("local function shoot("):code.index("_G.HG_CAM_RELEASE")]
        self.assertIn("local floorY = floorUnder(camXZ.X, camXZ.Z, tp.Y + 6, tp.Y)", shoot)


if __name__ == "__main__":
    unittest.main()
