"""Map audit pass 62 round 04: TravelDoors resets all travel state on death and spawn (TEST ONLY)."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TD_MAP = ROOT / "projects/hidden-gems/Server/TravelDoors.luau"
TD_BETA = ROOT / "projects/hidden-gems-beta/src/server/TravelDoors.luau"
ZS = ROOT / "projects/hidden-gems/src/client/ZoneSoundscape.luau"
CAP = ROOT / "captures/map-audit-pass62"


class MapPass62Round04(unittest.TestCase):
    def test_fix(self):
        for p in (TD_MAP, TD_BETA):
            src = p.read_text(encoding="utf-8")
            rst = src[src.index("local function resetTravel(player: Player)"):src.index("local function watchRespawn(player: Player)")]
            for needle in ("tokens[player] = (tokens[player] or 0) + 1", "lastTry[player] = nil", "busy[player] = nil", "tries[player] = nil", "pendingPass[player] = nil"):
                self.assertIn(needle, rst, str(p))
            wr = src[src.index("local function watchRespawn(player: Player)"):src.index("-- One fixed slot per rift.")]
            self.assertIn("player.CharacterRemoving:Connect", wr, str(p))
            self.assertIn("player.CharacterAdded:Connect", wr, str(p))
            start = src[src.index("function Doors.start()"):]
            self.assertIn("watchRespawn(player)", start, str(p))
            self.assertIn("Players.PlayerAdded:Connect(watchRespawn)", start, str(p))
            self.assertEqual(TD_MAP.read_text(encoding="utf-8"), TD_BETA.read_text(encoding="utf-8"))
        self.assertIn("FIRST TRY AFTER RESPAWN OK: 1", (CAP / "traveldoors-death-proof.log").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
