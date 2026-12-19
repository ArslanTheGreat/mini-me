"""Map pass 22 round 17: HG_OreDamage.dropChunk ray ignores water and CanCollide, so rubble lands in air or water."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
DMG = ROOT / 'projects/hidden-gems/Server/Top/HG_OreDamage.luau'
class MapPass22Round17(unittest.TestCase):
    def test_rubble_ray_flags(self) -> None:
        s = DMG.read_text(encoding="utf-8")
        self.assertIn('ray.IgnoreWater = true', s)
        self.assertIn('ray.RespectCanCollide = true', s)
