"""Map pass 23 round 19: OreBreak.cut slabs cast with a ray that ignores neither water nor non-colliding trim, so broken slabs land in air or water."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BRK = ROOT / 'projects/hidden-gems/Server/Top/OreBreak.luau'
class MapPass23Round19(unittest.TestCase):
    def test_break_ray_flags(self) -> None:
        s = BRK.read_text(encoding="utf-8")
        self.assertIn('params.IgnoreWater = true', s)
        self.assertIn('params.RespectCanCollide = true', s)
