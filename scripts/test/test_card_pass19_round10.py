"""Pass 19 round 10: the reveal mount gets a bold foot band."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_reveal_mount_foot_band(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Reveal foot band"', 'local cinemaFootBand = Instance.new("Frame")\ncinemaFootBand.Name = "Reveal foot band"\ncinemaFootBand.AnchorPoint = Vector2.new(0.5, 1)\ncinemaFootBand.Position = UDim2.new(0.5, 0, 1, -2)\ncinemaFootBand.Size = UDim2.new(1, -4, 0, 2)\ncinemaFootBand.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ncinemaFootBand.BackgroundTransparency = 0.45\ncinemaFootBand.BorderSizePixel = 0\ncinemaFootBand.ZIndex = 40\ncinemaFootBand.Parent = cinemaMount', 'cinemaMountBase.Parent = cinemaMount\n', 'local cinemaMountLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
