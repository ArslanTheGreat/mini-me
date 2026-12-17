"""World pass 3 round 2: FallSave BETA must check only the floor band under the feet."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class FallSaveGroundBandTest(unittest.TestCase):
    def test_has_ground_checks_only_the_floor_band(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function hasGround(")
            end = src.index("\nend", start) + 4
            block = src[start:end]
            self.assertIn("CFrame.new(cf.Position.X, cf.Position.Y - 3, cf.Position.Z)", block, path)
            self.assertIn("Vector3.new(2.5, 4, 2.5)", block, path)
            self.assertNotIn("cf.Position.Y - 9", block, path)
            self.assertNotIn("Vector3.new(2.5, 20, 2.5)", block, path)

    def test_overlap_still_respects_collision(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("overlapParams.RespectCanCollide = true", src, path)
            self.assertIn("overlapParams.FilterDescendantsInstances = { character }", src, path)


if __name__ == "__main__":
    unittest.main()
