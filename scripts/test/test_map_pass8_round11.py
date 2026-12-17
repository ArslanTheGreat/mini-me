"""Pass 8 round 11: BagClient guards its camera listener and rebinds after a camera swap."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "BagClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.bind = self.raw[self.raw.index("local function bindCamera()"):]

    def test_camera_listener_is_guarded_and_rebound(self) -> None:
        self.assertNotIn('workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize")', self.raw)
        self.assertIn("local camera = workspace.CurrentCamera", self.bind)
        self.assertIn("if camera and camera.GetPropertyChangedSignal then", self.bind)
        self.assertIn('cameraConnection = camera:GetPropertyChangedSignal("ViewportSize"):Connect(fitWidth)', self.bind)

    def test_swap_disconnects_the_old_camera_before_binding_the_new(self) -> None:
        self.assertIn("if camera == boundCamera", self.bind)
        self.assertIn("if cameraConnection then\n\t\tcameraConnection:Disconnect()\n\t\tcameraConnection = nil\n\tend", self.bind)
        self.assertLess(self.bind.index("cameraConnection:Disconnect()"), self.bind.index("boundCamera = camera"))
        self.assertLess(self.bind.index("boundCamera = camera"), self.bind.index("cameraConnection = camera:GetPropertyChangedSignal"))

    def test_current_camera_signal_is_guarded_and_bound_at_load(self) -> None:
        tail = self.raw[self.raw.index("-- a rotated screen"):]
        self.assertIn("if workspace.GetPropertyChangedSignal then", tail)
        self.assertIn('workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)', tail)
        connect_at = tail.index("workspace:GetPropertyChangedSignal(\"CurrentCamera\"):Connect(bindCamera)")
        self.assertLess(connect_at, tail.index("end\nbindCamera()", connect_at))
        self.assertLess(tail.index("end\nbindCamera()", connect_at), tail.index('return "BagClient ready"'))


if __name__ == "__main__":
    unittest.main()
