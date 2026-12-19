"""Pass 53 round 11: a met girl stays met after respawn and rejoin from the saved profile."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass51_pin import CLIENT, MAP_CLIENT, read, mirror, between
from card_pass53_pin import SERVER, MAP_SERVER, saved_src, STRICT_SAVED, clean_met, roster_rows


class T(unittest.TestCase):
    def test_met_survives_respawn_and_rejoin(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        saved = saved_src(src)
        self.assertIn(STRICT_SAVED, saved)
        self.assertIn("for _, g in ipairs(Roster.all) do", saved)
        self.assertIn("met[STARTER] = true", saved)
        self.assertIn("local function of(player)", src)
        self.assertIn("local savedOk, c = pcall(saved, player)", src)
        self.assertIn("local function persist(player)", src)
        self.assertIn("Save.save(player)", src)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("player.CharacterAdded:Connect(function()", client)
        rows = roster_rows()
        met = clean_met({"mica": True, "sable": True, "orla": True}, rows)
        self.assertTrue(met["mica"] and met["sable"] and met["orla"])
        self.assertEqual(sum(1 for v in met.values() if v), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
