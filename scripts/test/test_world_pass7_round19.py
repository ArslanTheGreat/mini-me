"""World pass 7 round 19: GemkinPanel must bind the live camera and rebind on CurrentCamera swaps."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GemkinPanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GemkinPanel.luau"

class T(unittest.TestCase):
    def test_bind_camera_follows_swaps_and_viewport(self):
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
                'camera:GetPropertyChangedSignal("ViewportSize")',
            ):
                self.assertIn(phrase, s, str(p))
            block = s[s.index("local function bindCamera()"):s.index('print("[Gemkin] button ready')]
            self.assertIn("placeButton()", block, str(p))
            self.assertIn("fitPanel()", block, str(p))
            self.assertNotIn('local camera = workspace.CurrentCamera\nif camera then\n\tcamera:GetPropertyChangedSignal("ViewportSize")', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
