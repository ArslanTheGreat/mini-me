"""Pass 44 round 06: an open detail reflows when the camera viewport changes size."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import CARDS, MAP_CARDS, read, mirror


class T(unittest.TestCase):
    def test_detail_viewport_signal(self) -> None:
        src = read(CARDS)
        mirror(self, CARDS, MAP_CARDS)
        self.assertIn("local detailViewportConn = nil", src)
        self.assertIn("local function bindDetailViewport()", src)
        block = src[src.index("local detailViewportConn = nil"):src.index("openDetail = function(target)")]
        for token in (
            "local camera = workspace.CurrentCamera",
            "if detailViewportConn then\n\t\tdetailViewportConn:Disconnect()\n\t\tdetailViewportConn = nil\n\tend",
            'detailViewportConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()',
            "if detail and detail.Visible then\n\t\t\t\tlayoutDetail()\n\t\t\tend",
            "bindDetailViewport()",
            'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindDetailViewport)',
        ):
            self.assertIn(token, block, token)


if __name__ == "__main__":
    unittest.main(verbosity=2)
