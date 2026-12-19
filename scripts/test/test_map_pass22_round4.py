"""Map pass 22 round 4: bindPads reads ReturnPad.Position without checking the ReturnPad is a BasePart."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GATE = ROOT / 'projects/hidden-gems/Server/Top/HG_TravelDoors.luau'
class MapPass22Round4(unittest.TestCase):
    def test_return_pad_class(self) -> None:
        s = GATE.read_text(encoding="utf-8")
        self.assertIn('local entrancePart = if entrance and entrance:IsA("BasePart") then entrance else nil', s)
        self.assertIn('local duplicate = back and entrancePart and key=="Wellmouth" and (pad.Position-entrancePart.Position).Magnitude < 2', s)
