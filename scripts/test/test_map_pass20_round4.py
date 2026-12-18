"""Map pass 20 round 4: map FloorPatch runs BETA-only floor slabs in HL/LM; the map copy must skip non-BETA."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects/hidden-gems/Server/FloorPatch.luau"
BETA = ROOT / "projects/hidden-gems-beta/src/server/FloorPatch.luau"
class MapPass20Round4(unittest.TestCase):
    def test_map_guard_precedes_the_build(self) -> None:
        s = MAP.read_text(encoding="utf-8")
        start = s[s.index("function FloorPatch.start"):]
        self.assertIn("HG_Beta_PlaceInfo", start)
        self.assertIn('mapKey.Value ~= "BETA"', start)
        self.assertLess(start.index('mapKey.Value ~= "BETA"'), start.index('workspace:FindFirstChild("HG_FloorPatch")'))
    def test_beta_floor_route_stays(self) -> None:
        s = BETA.read_text(encoding="utf-8")
        self.assertIn("Vector3.new(4019 + off[1], -116, 409 + off[2])", s)
        self.assertIn('folder.Name = "HG_FloorPatch"', s)
