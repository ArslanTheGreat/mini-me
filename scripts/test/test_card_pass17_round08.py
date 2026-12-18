"""Pass 17 round 8: dark rounded back behind the rank badge makes the tier badge easier to find."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_rank_badge_back(self) -> None:
        check_pin(self, '"Rank badge back"',
            '\tlocal rankBadgeBack = frame(root, "Rank badge back", UDim2.fromOffset(70, 89), UDim2.fromOffset(18, 18), TITLE_BAR_INK)\n'
            '\trankBadgeBack.BackgroundTransparency = 0.3\n'
            '\trankBadgeBack.ZIndex = 3\n'
            '\tlocal rankBadgeBackCorner = Instance.new("UICorner")\n'
            '\trankBadgeBackCorner.CornerRadius = UDim.new(0, 3)\n'
            '\trankBadgeBackCorner.Parent = rankBadgeBack',
            'rankBadge.TextStrokeTransparency = 0.65', '-- 6b. the ability line in the text box')


if __name__ == "__main__":
    unittest.main(verbosity=2)
