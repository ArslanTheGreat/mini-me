"""Map pass 20 round 11: map DeepWellClient ready toast can cover the open Deep Well screen or reveal."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/DeepWellClient.luau"
MAP = ROOT / "projects/hidden-gems/Client/DeepWellClient.luau"
class MapPass20Round11(unittest.TestCase):
    def test_ready_toast_gives_way(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            block = s[s.index("readyEvent.OnClientEvent:Connect"):]
            self.assertIn("if screen.Visible or reveal.Visible then", block)
            self.assertLess(block.index("if screen.Visible or reveal.Visible then"), block.index("readyToken += 1"))
