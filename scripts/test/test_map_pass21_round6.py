"""Map pass 21 round 6: OreRevamp.near reads root.Position without checking the root is a BasePart."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / "projects/hidden-gems/Server/Top/OreRevamp.luau"
class MapPass21Round6(unittest.TestCase):
    def test_near_root_class(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        self.assertIn('return root and root:IsA("BasePart") and hum and hum.Health > 0 and (root.Position-t.Position).Magnitude <= E.oreReach', s)
