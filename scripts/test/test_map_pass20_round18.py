"""Map pass 20 round 18: GemkinPanel fitPanel ignores the viewport width on a narrow phone."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GemkinPanel.luau"
MAP = ROOT / "projects/hidden-gems/Client/GemkinPanel.luau"
class MapPass20Round18(unittest.TestCase):
    def test_panel_width_clamped_to_viewport(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            fit = s[s.index("local function fitPanel()"):s.index("-- At boot the shop publishes")]
            self.assertIn("local vw = finiteNumber(camera and camera.ViewportSize.X, 320)", fit)
            self.assertIn("local width = math.min(PANEL_W, math.max(240, vw - 24))", fit)
            self.assertIn("panel.Size = UDim2.fromOffset(width, math.min(PANEL_H, math.max(220, vh - 16)))", fit)
