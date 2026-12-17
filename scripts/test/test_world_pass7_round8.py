"""World pass 7 round 8: QualityClient settings panel must follow CurrentCamera swaps."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "QualityClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "QualityClient.luau"

class T(unittest.TestCase):
    def test_settings_panel_binds_and_rebinds_camera(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            for phrase in (
                "local boundCamera = nil",
                "local hasBound = false",
                "local viewportConnection = nil",
                "local function bindCamera()",
                "if hasBound and camera == boundCamera then",
                "viewportConnection:Disconnect()",
                'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)',
                "bindCamera()",
                "finiteNumber(camera and camera.ViewportSize.X, 1280)",
            ):
                self.assertIn(phrase, s, str(p))
            self.assertIn("placePanel()", s, str(p))
            self.assertNotIn("local camera = workspace.CurrentCamera\n\tif camera then\n\t\tcamera:GetPropertyChangedSignal(\"ViewportSize\"):Connect(function()", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
