"""Map pass 23 round 2: bindPads skips a non-string WarpTo only after checking truthiness, so a boolean WarpTo reaches ObjectText or Places."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GATE = ROOT / 'projects/hidden-gems/Server/Top/HG_TravelDoors.luau'
class MapPass23Round2(unittest.TestCase):
    def test_warp_to_type_guard(self) -> None:
        s = GATE.read_text(encoding="utf-8")
        self.assertIn('local key = pad:GetAttribute("WarpTo")', s)
        self.assertIn('if type(key) ~= "string" then continue end', s)
        self.assertNotIn('local key=pad:GetAttribute("WarpTo")\n\t\tif not key then continue end', s)
