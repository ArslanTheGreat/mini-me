"""Pass 18 round 19: stone ring around the companion card back medallion."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_back_medallion_ring(self) -> None:
        check_pin(self, COMP, MAP_COMP, '"Back medallion ring"',
            '\tlocal backMedallionRing = Instance.new("UIStroke")\n\tbackMedallionRing.Name = "Back medallion ring"\n\tbackMedallionRing.Color = Color3.fromRGB(186, 176, 158)\n\tbackMedallionRing.Thickness = 1.5\n\tbackMedallionRing.Transparency = 0.4\n\tbackMedallionRing.ApplyStrokeMode = Enum.ApplyStrokeMode.Border\n\tbackMedallionRing.Parent = backMedallion\n',
            'backMedallion.Parent = back', 'for _, bracket in ipairs({')


if __name__ == "__main__":
    unittest.main(verbosity=2)
