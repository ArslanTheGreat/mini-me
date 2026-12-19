"""Pass 50 round 08: death and respawn hide the old card and restore state."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_respawn_hide_restore(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function hideAllCards()", src)
        block = between(src, "player.CharacterRemoving:Connect(function()", "-- ---------------------------------------------------------------- the trail") if "player.CharacterRemoving:Connect(function()" in src else src
        self.assertIn("hideAllCards()", block)
        loop = src[src.index("RunService.RenderStepped:Connect(function(dt)"):]
        root_guard = between(loop, "if not r then", "end\n\t\tlocal t = os.clock() - t0")
        self.assertIn("hideAllCards()", root_guard)


if __name__ == "__main__":
    unittest.main(verbosity=2)
