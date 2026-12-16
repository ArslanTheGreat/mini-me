"""Round 19 audit guards: PhotoHelper exposes HG_SHOT, caches lookups and releases the camera hold.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
SHOT = CLIENT / "PhotoHelper.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round19Audit(unittest.TestCase):
    def test_documented_shot_entry_exists(self) -> None:
        text = read(SHOT)
        self.assertIn("_G.HG_CAM_RELEASE = releaseCamera", text)
        self.assertIn("_G.HG_SHOT = function(name, distance, height, angleDegrees)", text)
        self.assertIn("return shoot(name, distance, height, angleDegrees)", text)

    def test_release_disconnects_and_restores_camera_type(self) -> None:
        text = read(SHOT)
        release = text[text.index("local function releaseCamera()"):text.index("local function holdCamera()")]
        self.assertIn("local conn = _G.HG_CAM_CONN", release)
        self.assertIn("_G.HG_CAM_CONN = nil", release)
        self.assertIn("_G.HG_CAM = nil", release)
        self.assertIn("conn:Disconnect()", release)
        self.assertIn("cam.CameraType = Enum.CameraType.Custom", release)

    def test_camera_hold_reads_current_camera_and_guards_camera_type(self) -> None:
        text = read(SHOT)
        hold = text[text.index("local function holdCamera()"):text.index("local function shoot(")]
        self.assertIn("local cam = workspace.CurrentCamera", hold)
        self.assertIn("if cam.CameraType ~= Enum.CameraType.Scriptable then", hold)
        self.assertEqual(1, hold.count("cam.CameraType = Enum.CameraType.Scriptable"))
        self.assertNotIn("local cam = workspace.CurrentCamera\n", text[:text.index("local function releaseCamera()")])

    def test_part_lookup_is_cached_and_uses_recursive_find(self) -> None:
        text = read(SHOT)
        find = text[text.index("local function findPart(name)"):text.index("local function floorUnder")]
        self.assertIn("local partCache = {}", text)
        self.assertIn("local cached = partCache[wanted]", find)
        self.assertIn("if cached and cached.Parent then", find)
        self.assertIn('d:FindFirstChildWhichIsA("BasePart", true)', find)
        self.assertNotIn("d:GetDescendants()", find)
        self.assertIn("string.find(string.lower(d.Name), wanted, 1, true)", find)


if __name__ == "__main__":
    unittest.main()
