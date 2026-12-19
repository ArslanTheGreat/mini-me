"""PhotoHelper.releaseCamera rejects malformed saved camera type.

Fresh fault: releaseCamera restored _G.HG_CAM_TYPE straight into cam.CameraType, so a non-enum saved value errored the release instead of falling back to Custom.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/PhotoHelper.luau'
M = ROOT / 'projects/hidden-gems/Client/PhotoHelper.luau'


class T(unittest.TestCase):
    def test_release_guards_saved_camera_type(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function releaseCamera()'):s.index('local function holdCamera()')]
            self.assertIn('if prior ~= nil and typeof(prior) == "EnumItem" and prior ~= Enum.CameraType.Scriptable then', block, str(p))
            self.assertLess(block.index('if prior ~= nil and typeof(prior) == "EnumItem"'), block.index('cam.CameraType = prior'), str(p))
            self.assertNotIn('if prior ~= nil and prior ~= Enum.CameraType.Scriptable then', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
