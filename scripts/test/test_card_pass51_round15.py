"""Pass 51 round 15: meeting a girl while the collection is on screen clears her veil and updates the count."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, read, mirror, between, grid_src


class T(unittest.TestCase):
    def test_live_meet_on_screen(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        refresh = between(client, "function refreshAllNow()", "-- Pass 90: the CARDS button is gone")
        self.assertIn("local ok, fresh = pcall(function()", refresh)
        self.assertIn("pcall(drawPageNow)", refresh)
        self.assertNotIn("refreshCompanion", refresh)
        self.assertIn("if ok and type(fresh) == \"table\" then", refresh)
        grid = grid_src(client)
        self.assertIn("CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = CardArt.bondFraction(girl.bond) })", grid)
        self.assertIn('countLabel:SetAttribute("Complete", total > 0 and metCount == total and visibleTotal > 0 and visibleMet == visibleTotal)', grid)
        self.assertIn("if not met then\n\t\tlocal coverVeil = frame(cover, \"Redesign veil\"", art)


if __name__ == "__main__":
    unittest.main(verbosity=2)
