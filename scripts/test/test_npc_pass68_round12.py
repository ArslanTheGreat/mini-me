import unittest
from npc_pass68_helpers import deepwell_src


class NpcPass68Round12(unittest.TestCase):
    def test_target1_camera_and_workspace_property_signals_nil_are_safe(self):
        src = deepwell_src()
        for needle in [
            'safeConnect("deepwell.workspace.CurrentCamera", workspace, "GetPropertyChangedSignal", bindCamera, "CurrentCamera")',
            'viewportConnection = safeConnect("deepwell.camera.ViewportSize." .. tostring(camera), camera, "GetPropertyChangedSignal", layoutAll, "ViewportSize")',
            'camera:GetPropertyChangedSignal("ViewportSize"):Connect(layoutAll)',
            'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)',
            "viewportConnection:Disconnect()",
            "bindCamera()",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
