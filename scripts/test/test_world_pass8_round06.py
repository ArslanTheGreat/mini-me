"""World pass 8 round 6: GuidePanel must rebind its viewport listener when the camera is swapped."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidePanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GuidePanel.luau"


class T(unittest.TestCase):
    def test_bind_camera_rebinds_and_disconnects(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            for phrase in (
                "local boundCamera = nil",
                "local guideViewportConn = nil",
                "local function bindCamera()",
                "if camera == boundCamera then",
                "guideViewportConn:Disconnect()",
                'guideViewportConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()',
                'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)',
                "bindCamera()",
            ):
                self.assertIn(phrase, s, str(p))
            self.assertNotIn('local camera = workspace.CurrentCamera\nif camera then\n\tcamera:GetPropertyChangedSignal("ViewportSize"):Connect(function()', s, str(p))
            tail = s[s.index("local function bindCamera()"):]
            self.assertIn("fit()", tail, str(p))
            self.assertIn("placeButton()", tail, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
