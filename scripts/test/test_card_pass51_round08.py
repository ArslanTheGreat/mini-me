"""Pass 51 round 08 (refreshed pass 62): a not-met card tap opens nothing and never changes the party."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import CLIENT, MAP_CLIENT, read, mirror, grid_src


class T(unittest.TestCase):
    def test_not_met_card_tap(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        grid = grid_src(src)
        self.assertIn("if not girl.met and girl.id ~= nil and not", grid)
        lock = grid.index("if not girl.met and girl.id ~= nil and not")
        branch = grid[lock:]
        for token in (
            "local lockedButton = Instance.new(\"TextButton\")",
            "lockedButton.Size = UDim2.fromScale(1, 1)",
            "lockedButton.BackgroundTransparency = 1",
            "lockedButton.Text = \"\"",
            "lockedButton.AutoButtonColor = false",
            "lockedButton.Active = true",
            "lockedButton.ZIndex = 40",
        ):
            self.assertIn(token, branch, token)
        self.assertNotIn("openDetail(girl)", branch, "pass 62: locked tap opens nothing")
        self.assertNotIn("PartyFn", branch)
        self.assertNotIn("refreshAllNow()", branch)
        self.assertIn("if touchDragMoved then", branch)
        self.assertIn("if touchDragCooldown() then", branch)
        self.assertIn("return", branch)


if __name__ == "__main__":
    unittest.main(verbosity=2)
