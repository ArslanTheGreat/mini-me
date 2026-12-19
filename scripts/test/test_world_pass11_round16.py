"""World pass 11 round 16: PhotoHelper releaseCamera restores the camera type it replaced.

Fresh fault: holdCamera forced Scriptable without saving the prior CameraType, and release always
set Custom, so a camera that was Follow or Orbital lost its type after a proof shot.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoHelper.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "PhotoHelper.luau"


class T(unittest.TestCase):
    def test_hold_saves_prior_camera_type_and_release_restores_it(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            hold = s[s.index("local function holdCamera()"):s.index("local function shoot(")]
            release = s[s.index("local function releaseCamera()"):s.index("local function holdCamera()")]
            self.assertIn("_G.HG_CAM_TYPE = cam.CameraType", hold, str(p))
            self.assertLess(hold.index("if cam.CameraType ~= Enum.CameraType.Scriptable then"), hold.index("_G.HG_CAM_TYPE = cam.CameraType"), str(p))
            self.assertLess(hold.index("_G.HG_CAM_TYPE = cam.CameraType"), hold.index("cam.CameraType = Enum.CameraType.Scriptable"), str(p))
            self.assertIn("local prior = _G.HG_CAM_TYPE", release, str(p))
            self.assertIn("_G.HG_CAM_TYPE = nil", release, str(p))
            self.assertIn("cam.CameraType = prior", release, str(p))
            self.assertIn("cam.CameraType = Enum.CameraType.Custom", release, str(p))
            self.assertLess(release.index("cam.CameraType = prior"), release.index("cam.CameraType = Enum.CameraType.Custom"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
