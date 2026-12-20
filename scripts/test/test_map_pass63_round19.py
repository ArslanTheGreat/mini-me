"""Map audit pass 63 round 19: Death reset and ZoneSoundscape unmute source stay intact (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass63"


class MapPass63Round19(unittest.TestCase):
    def test_fix(self):
        for p in (TD_MAP, TD_BETA):
            src = p.read_text(encoding="utf-8")
            rst = src[src.index("local function resetTravel(player: Player)"):src.index("local function watchRespawn(player: Player)")]
            for needle in ("pendingPass[player] = nil", "lastTry[player] = nil", "busy[player] = nil", 'player:SetAttribute("BETA_TravelState", "idle")'):
                self.assertIn(needle, rst, str(p))
            self.assertIn("player.CharacterRemoving:Connect", src, str(p))
            self.assertIn("player.CharacterAdded:Connect", src, str(p))
            watch = src[src.index("local function watchArrival(player: Player, layout)"):src.index("-- ---------------------------------------------------------------- the jump")]
            self.assertIn("local firstArrival = true", watch, str(p))
            self.assertIn("if placeOnArrival(player, char, layout) and firstArrival then", watch, str(p))
            self.assertIn("firstArrival = false", watch, str(p))
            self.assertIn("lastTry[player] = os.clock()", watch, str(p))
            place = src[src.index("local function placeOnArrival(player: Player, char: Model, layout): boolean"):src.index("local function watchArrival(player: Player, layout)")]
            self.assertNotIn("lastTry[player] = os.clock()", place, str(p))
        self.assertEqual(TD_MAP.read_text(encoding="utf-8"), TD_BETA.read_text(encoding="utf-8"))
        z = ZS.read_text(encoding="utf-8")
        self.assertIn('connect(player:GetAttributeChangedSignal("BETA_TravelState"), on_travel_state)', z)
        self.assertIn("respawnHold = false", z)
        self.assertIn("DEATH_MUTED_CLEARED: 1", (CAP / "death-muted-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
