"""Pass 11 carry round 2: Save conflict marks the player even after the session left."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SAVE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Save.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound2(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SAVE.read_text(encoding="utf-8")
        self.helper = self.raw[self.raw.index("local function markConflict"):self.raw.index("-- The retry worker.")]
        self.worker = self.raw[self.raw.index("-- The retry worker."):self.raw.index("function Save.leave(player)")]
        self.flush = self.raw[self.raw.index("function Save.flush()"):self.raw.index("function Save.push(player)")]

    def test_mark_conflict_keeps_the_pending_player_and_uses_it(self) -> None:
        self.assertIn("local function markConflict(key, who)", self.helper)
        self.assertIn("who:SetAttribute(\"HG_SaveState\", \"conflict\")", self.helper)
        self.assertIn("player = player,", self.raw)
        self.assertIn("markConflict(key, entry.player)", self.worker)
        self.assertIn("markConflict(key, entry.player)", self.flush)

    def test_conflict_after_leave_still_marks_the_player(self) -> None:
        sessions = {}
        attrs = {}

        def mark_conflict(key: str, who) -> None:
            for player, session in list(sessions.items()):
                if session["key"] == key:
                    session["writable"] = False
                    attrs[player] = "conflict"
            if who is not None:
                attrs[who] = "conflict"

        sessions["p1"] = {"key": "Player_1"}
        mark_conflict("Player_1", None)
        self.assertEqual("conflict", attrs["p1"])
        del sessions["p1"]
        mark_conflict("Player_1", "p1")
        self.assertEqual("conflict", attrs["p1"])


if __name__ == "__main__":
    unittest.main()
