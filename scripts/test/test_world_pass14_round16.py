"""GuidePanel.bindCamera checks camera signal method.

Fresh fault: bindCamera called camera:GetPropertyChangedSignal without checking the camera object had that method, erroring on a minimal camera.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/GuidePanel.luau'
M = ROOT / 'projects/hidden-gems/Client/GuidePanel.luau'


class T(unittest.TestCase):
    def test_bind_camera_checks_signal_method(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function bindCamera()'):s.index('workspace:GetPropertyChangedSignal("CurrentCamera")')]
            self.assertIn('\tif camera and camera.GetPropertyChangedSignal then\n\t\tguideViewportConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()', block, str(p))
            self.assertLess(block.index('\tif camera and camera.GetPropertyChangedSignal then'), block.index('guideViewportConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()'), str(p))
            self.assertNotIn('\tif camera then\n\t\tguideViewportConn = camera:GetPropertyChangedSignal', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
