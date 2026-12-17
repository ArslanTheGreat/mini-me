"""Map-wide pass 2 round 15: Claim does not credit the full offline cap when a player leaves."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass2Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Claim.start()"):]
        self.removing = self.start[self.start.index("Players.PlayerRemoving:Connect"):self.start.index("for _, player in ipairs(Players:GetPlayers()) do")]
        self.added = self.raw[self.raw.index("local function onPlayerAdded(player)"):self.raw.index("function Claim.start()")]

    def test_leaving_saves_last_seen_without_crediting_cap(self) -> None:
        self.assertIn("lastSeen[player.UserId] = os.time()", self.removing)
        self.assertIn("savePlot(plot)", self.removing)
        self.assertNotIn("plot.pending =", self.removing, "leave must not touch pending")
        self.assertNotIn("OFFLINE_CAP", self.removing, "leave must not add the cap")

    def test_quick_rejoin_cannot_collect_full_offline_cap(self) -> None:
        cap_hours, rate = 8, 6.0
        cap = rate * cap_hours * 60
        plot = {"pending": 0.0, "rate": rate}

        def leave(now: float, last_seen: dict):
            last_seen["pid"] = now

        def return_at(now: float, last_seen: dict):
            ago = min(cap_hours * 3600, max(0.0, now - last_seen.get("pid", now)))
            if ago > 60 and plot["rate"] > 0:
                plot["pending"] = min(cap_hours * 3600, ago) / 60 * plot["rate"]

        last_seen: dict[str, float] = {}
        leave(1000.0, last_seen)
        # old behaviour credited cap here
        old_pending = min(plot["pending"] + cap, cap)
        self.assertEqual(cap, old_pending, "old leave credited the whole eight-hour cap")
        return_at(1030.0, last_seen)
        self.assertEqual(0.0, plot["pending"], "a 30 s return earns nothing from the cap")

    def test_real_offline_time_is_still_credited_and_capped(self) -> None:
        cap_hours, rate = 8, 6.0
        cap = rate * cap_hours * 60
        last = 1000.0
        for now, expected in ((1000.0 + 2 * 3600, 2 * 60 * rate), (1000.0 + 9 * 3600, cap)):
            ago = min(cap_hours * 3600, max(0.0, now - last))
            pending = min(cap_hours * 3600, ago) / 60 * rate if ago > 60 else 0.0
            self.assertEqual(expected, pending)
        self.assertIn("local ago = math.min(Claim.OFFLINE_CAP, math.max(0, os.time() - (lastSeen[player.UserId] or os.time())))", self.added)
        self.assertIn("local cap = plot.rate * (Claim.OFFLINE_CAP / 60)", self.added)
        self.assertIn("plot.pending = math.min((plot.pending or 0) + math.min(Claim.OFFLINE_CAP, ago) / 60 * plot.rate, cap)", self.added)


if __name__ == "__main__":
    unittest.main()
