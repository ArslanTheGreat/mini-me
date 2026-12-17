"""Pass 8 round 10: GuidanceHud panels fit a 320 px phone and rebind on camera swap."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidanceHud.luau"


class MapPass8Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.layout = self.raw[self.raw.index("local function layout()"):self.raw.index("local boundCamera = nil")]

    def test_width_is_clamped_to_the_viewport_with_a_margin(self) -> None:
        self.assertIn("local viewport = camera and camera.ViewportSize or Vector2.new(320, 568)", self.layout)
        self.assertIn("local width = math.min(566, math.max(280, viewport.X - 24))", self.layout)
        # Round 13 close (4badffcd): narrow phones get a taller panel for wrapped quest text.
        self.assertIn("local narrow = width < 460", self.layout)
        self.assertIn("panel.Size = UDim2.fromOffset(width, narrow and 114 or 96)", self.layout)
        self.assertIn("field.Size = UDim2.fromOffset(width, 118)", self.layout)
        self.assertIn("guidePanel.Size = UDim2.fromOffset(width, guideHeight)", self.layout)

    def test_guide_panel_and_lines_fit_the_screen_height(self) -> None:
        self.assertIn("local guideHeight = math.min(250, math.max(150, viewport.Y - 360 - 12))", self.layout)
        self.assertIn("guideLines.Size = UDim2.new(1, -32, 0, math.min(160, math.max(80, guideHeight - 50)))", self.layout)
        self.assertIn("local guideLines = Instance.new(\"Frame\")", self.raw)

    def test_camera_swap_and_resize_rebind_layout(self) -> None:
        bind = self.raw[self.raw.index("local function bindCamera()"):self.raw.index("if workspace.GetPropertyChangedSignal then")]
        self.assertIn("if cameraConnection then\n\t\tcameraConnection:Disconnect()", bind)
        # Round 13 close (4badffcd): ViewportSize connects checkViewport, not layout directly.
        self.assertIn('cameraConnection = camera:GetPropertyChangedSignal("ViewportSize"):Connect(checkViewport)', bind)
        self.assertIn("if workspace.GetPropertyChangedSignal then\n\tworkspace:GetPropertyChangedSignal(\"CurrentCamera\"):Connect(bindCamera)", self.raw)
        self.assertIn("end\nbindCamera()", self.raw)
        self.assertLess(self.raw.index("bindCamera()"), self.raw.index("RunService.RenderStepped:Connect"))


if __name__ == "__main__":
    unittest.main()
