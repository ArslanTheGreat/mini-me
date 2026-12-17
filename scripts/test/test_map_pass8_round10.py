"""Pass 8 round 10: GuidanceHud panels fit a 320 px phone and rebind on camera swap."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidanceHud.luau"
HUD_LAYOUT = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "HudLayout.luau"


class MapPass8Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.hud_layout = HUD_LAYOUT.read_text(encoding="utf-8")
        self.layout = self.raw[self.raw.index("local function layout()"):self.raw.index("local boundCamera = nil")]

    def test_width_is_clamped_to_the_viewport_with_a_margin(self) -> None:
        self.assertIn("local viewport = camera and camera.ViewportSize or Vector2.new(320, 568)", self.layout)
        # Map audit round 15 (14fa9a75): width and height rules moved into HudLayout.guidePanel.
        self.assertIn("local vp = HudLayout.viewport(viewport.X, viewport.Y)", self.layout)
        self.assertIn("local gp = HudLayout.guidePanel(vp)", self.layout)
        self.assertIn("local width = gp.w", self.layout)
        guide = self.hud_layout[self.hud_layout.index("function HudLayout.guidePanel(vp)"):
                                 self.hud_layout.index("function HudLayout.bagRect(vp")]
        self.assertIn("local width = math.min(566, math.max(180, vp.w - 24))", guide)
        self.assertIn("local cardRoom = cardLeft - HudLayout.ControlEdge - HudLayout.GAP_MIN", guide)
        self.assertIn("width = math.min(width, cardRoom)", guide)
        self.assertIn("local h = if width < 460 then 114 else 96", guide)
        self.assertIn("local narrow = width < 460", self.layout)
        self.assertIn("panel.Position = UDim2.fromOffset(gp.x, gp.y)", self.layout)
        self.assertIn("panel.Size = UDim2.fromOffset(width, gp.h)", self.layout)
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
