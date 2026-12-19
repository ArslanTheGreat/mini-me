"""World pass 13 round 7: VillageReveal.bindCamera requires camera.GetPropertyChangedSignal.

Fresh fault: bindCamera called camera:GetPropertyChangedSignal with no method check, so a camera
object without the signal method errored the reveal card bind.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageReveal.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "VillageReveal.luau"


class T(unittest.TestCase):
    def test_bind_camera_checks_signal_method(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function bindCamera()"):s.index("workspace:GetPropertyChangedSignal")]
            self.assertIn("if camera and camera.GetPropertyChangedSignal then", block, str(p))
            self.assertLess(block.index("if camera and camera.GetPropertyChangedSignal then"),
                            block.index('viewportConnection = camera:GetPropertyChangedSignal("ViewportSize")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
