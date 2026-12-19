"""Pass 16 round 13: bold 2 px stone base bar closes the bottom of the card frame."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round13(unittest.TestCase):
    def test_frame_base_bar(self) -> None:
        check_pin(
            self, "Frame base bar",
            '\tlocal frameBaseBar = frame(root, "Frame base bar", UDim2.fromOffset(6, 136), UDim2.fromOffset(84, 2), Color3.fromRGB(186, 176, 158))\n'
            '\tframeBaseBar.BackgroundTransparency = 0.3\n'
            '\tframeBaseBar.ZIndex = 3',
            'frameBaseEdge.ZIndex = 2', 'local frameSide = frame(root, "Frame side"',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
