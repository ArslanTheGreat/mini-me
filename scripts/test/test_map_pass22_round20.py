"""Map pass 22 round 20: FindGround.solidGroundAt builds an overlap box from non-finite or non-positive values."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GROUND = ROOT / 'projects/hidden-gems/Server/FindGround.luau'
class MapPass22Round20(unittest.TestCase):
    def test_solid_ground_finite_guard(self) -> None:
        s = GROUND.read_text(encoding="utf-8")
        self.assertIn('local function finiteNumber(value: any): boolean', s)
        self.assertIn('if typeof(at) ~= "Vector3" or not (finiteNumber(at.X) and finiteNumber(at.Y) and finiteNumber(at.Z)) then return false end', s)
        self.assertIn('if not finiteNumber(top) or not finiteNumber(reach) or reach <= 0 then return false end', s)
