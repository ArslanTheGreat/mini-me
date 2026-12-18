"""Map pass 20 round 13: SeamRush.freeSpot trusts non-finite tier values into a NaN rush spot."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/SeamRush.luau"
MAP = ROOT / "projects/hidden-gems/Server/SeamRush.luau"
class MapPass20Round13(unittest.TestCase):
    def test_tier_fields_and_spot_finite(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            block = s[s.index("local function freeSpot("):s.index("-- ---------------------------------------------------------------- the announcement")]
            self.assertIn("local function finite(value)", block)
            self.assertIn("if not finite(tier.width) or not finite(tier.z0) or not finite(tier.z1) or not finite(tier.floor)", block)
            self.assertIn("or tier.width <= 10 or tier.z1 <= tier.z0 then", block)
            self.assertIn("local spot = Vector3.new(x, tier.floor + 2, z)", block)
            self.assertIn("if not (finite(spot.X) and finite(spot.Y) and finite(spot.Z)) then", block)
            self.assertGreater(block.index("if not (finite(spot.X)"), block.index("local spot = Vector3.new(x, tier.floor + 2, z)"))
