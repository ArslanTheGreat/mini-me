"""Map pass 20 round 1: Deep Well arrival light delay: DeepGate pre-streams and ZoneLight refreshes at once."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BZ = ROOT / "projects/hidden-gems-beta/src/server/ZoneLight.luau"
MZ = ROOT / "projects/hidden-gems/Server/ZoneLight.luau"
GATE = ROOT / "projects/hidden-gems/Server/Top/HG_DeepGate.luau"
class MapPass20Round1(unittest.TestCase):
    def test_zone_light_has_refresh_and_root_guard(self) -> None:
        for path in (BZ, MZ):
            s = path.read_text(encoding="utf-8")
            self.assertIn("function ZoneLight.refresh()", s)
            self.assertIn("local function update(applyDay)", s)
            self.assertIn('root and root:IsA("BasePart") and zoneOf(root.Position) or nil', s)
            self.assertNotIn("Lighting.ClockTime =", s)
    def test_gate_prestreams_before_move_and_refreshes(self) -> None:
        s = GATE.read_text(encoding="utf-8")
        self.assertIn("RequestStreamAroundAsync", s)
        self.assertIn("refreshZone()", s)
        self.assertLess(s.index("RequestStreamAroundAsync"), s.index("root.CFrame ="))
        self.assertLess(s.index("root.CFrame ="), s.index("refreshZone()", s.index("root.CFrame =")))
