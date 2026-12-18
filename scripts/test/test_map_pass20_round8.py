"""Map pass 20 round 8: map DeepWellClient has no short-height banner/card/summary layout at 320 px."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/DeepWellClient.luau"
MAP = ROOT / "projects/hidden-gems/Client/DeepWellClient.luau"
class MapPass20Round8(unittest.TestCase):
    def test_map_has_short_height_layout(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function viewportH(): number", s)
            self.assertIn("local short = viewportH() < 520", s)
            self.assertIn("summaryCard.Size = UDim2.fromOffset(fit(470), sh)", s)
            self.assertIn("local h = math.min(340, math.max(280, viewportH() - 8))", s)
    def test_map_copy_matches(self) -> None:
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))
