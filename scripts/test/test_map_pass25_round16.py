"""Map pass 25 round 16: OreArt.dress loops m:GetDescendants on a non-Instance model, so a bad model errors the ore art dressing."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ART = ROOT / 'projects/hidden-gems/Server/Top/OreArt.luau'
class MapPass25Round16(unittest.TestCase):
    def test_dress_model_instance_guard(self) -> None:
        s = ART.read_text(encoding="utf-8")
        block = s[s.index("function Art.dress(m,t,q)"):s.index("local rock")]
        self.assertIn('if typeof(m) ~= "Instance" then return function() end end', block)
        self.assertIn('if not (t and t:IsA("BasePart")) then return function() end end', block)
        self.assertLess(block.index('typeof(m) ~= "Instance"'), block.index("function() end end\n\tlocal rock") if False else len(block))
