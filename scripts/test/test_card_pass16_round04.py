"""Pass 16 round 4: bold 2 px stone title foot separates the name bar from the art."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round04(unittest.TestCase):
    def test_title_foot(self) -> None:
        check_pin(
            self, "Title foot",
            '\tlocal titleFoot = frame(root, "Title foot", UDim2.fromOffset(6, 37), UDim2.fromOffset(84, 2), Color3.fromRGB(186, 176, 158))\n'
            '\ttitleFoot.BackgroundTransparency = 0.35\n'
            '\ttitleFoot.ZIndex = 3',
            'titleAccent.ZIndex = 2', '-- 2. the art window',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
