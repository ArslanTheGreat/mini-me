"""World pass 8 round 4: BagClient must survive a missing camera and non-finite viewport width."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "BagClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "BagClient.luau"


class T(unittest.TestCase):
    def test_fit_width_is_finite_and_camera_rebinds(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            for phrase in (
                "local function finiteNumber(value, fallback)",
                "value == value and value ~= math.huge and value ~= -math.huge",
                "local screen = math.max(finiteNumber(viewport.X, 360), finiteNumber(snipe.AbsoluteSize.X, 0))",
                "local boundCamera = nil",
                "local bagViewportConn = nil",
                "local function bindCamera()",
                "if camera == boundCamera then",
                "bagViewportConn:Disconnect()",
                'bagViewportConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(fitWidth)',
                'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)',
            ):
                self.assertIn(phrase, s, str(p))
            self.assertNotIn('workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(function()', s, str(p))
            fit = s[s.index("local function fitWidth()"):s.index("local function closeBag()")]
            self.assertIn("local camera = workspace.CurrentCamera", fit, str(p))
            self.assertIn("finiteNumber(viewport.X, 360)", fit, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
