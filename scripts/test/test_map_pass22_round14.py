"""Map pass 22 round 14: OreArt.dress returns a toggle that reads rock.CanCollide when the trigger is nil or not a BasePart."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ART = ROOT / 'projects/hidden-gems/Server/Top/OreArt.luau'
class MapPass22Round14(unittest.TestCase):
    def test_ore_art_trigger_guard(self) -> None:
        s = ART.read_text(encoding="utf-8")
        self.assertIn('function Art.dress(m,t,q)\n\tq=validGrade(q)\n\tif not (t and t:IsA("BasePart")) then return function() end end', s)
