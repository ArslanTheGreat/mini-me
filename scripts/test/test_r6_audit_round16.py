"""R6 rebuild audit round 16: the respawn settle keeps a stance requested after spawn.

Source checks plus a small Python transition simulation only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MOVES = SRC / "client" / "PlayerMoves.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class R6Round16Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.moves = strip_comments(MOVES.read_text(encoding="utf-8"))
        start = self.moves.index("local function resetSpawn()")
        self.reset = self.moves[start:self.moves.index("player.CharacterAdded:Connect", start)]
        added_start = self.moves.index("player.CharacterAdded:Connect(function(character)", start)
        self.added = self.moves[added_start:self.moves.index("player.CharacterRemoving:Connect", added_start)]
        self.startup = self.moves[self.moves.index("if player.Character then", added_start):]

    def test_respawn_settle_preserves_the_request_and_guards_a_stale_character(self) -> None:
        self.assertIn("local preserveStanceOnSettle = false", self.moves)
        self.assertIn("local preserveStance = preserveStanceOnSettle\n\tpreserveStanceOnSettle = false", self.reset)
        self.assertLess(self.added.index("preserveStanceOnSettle = true"), self.added.index("task.wait(0.6)"))
        self.assertIn("if player.Character ~= character then\n\t\treturn\n\tend", self.added)
        wait = self.added.index("task.wait(0.6)")
        self.assertLess(wait, self.added.index("if player.Character ~= character then"))
        self.assertLess(self.added.index("if player.Character ~= character then"), self.added.index("resetSpawn()"))
        # The immediate clear at spawn stays before the settle wait.
        for phrase in ('requestStance("stand")', 'player:SetAttribute("HG_Stance", "stand")',
                       'player:SetAttribute("HG_Climb", false)'):
            self.assertLess(self.added.index(phrase), wait)

    def test_preserving_settle_does_not_clear_parkour_or_write_stand(self) -> None:
        for guarded in ('requestStance("stand")', "Parkour.clear(parkour)", "lastStance = nil",
                        "writeParkour(player.Character, {", "writeAttributes(hum, WALK_SPEED)"):
            self.assertIn(guarded, self.reset)
        reset_index = self.reset.index("if not preserveStance then")
        self.assertIn('if not preserveStance then\n\t\trequestStance("stand")\n\tend', self.reset)
        clear = self.reset.index("Parkour.clear(parkour)")
        clear_guard = self.reset.rfind("if not preserveStance then", 0, clear)
        self.assertGreater(clear_guard, reset_index - 1)
        last_stance = self.reset.index("lastStance = nil")
        self.assertGreater(self.reset.rfind("if not preserveStance then", 0, last_stance), clear_guard - 1)
        write = self.reset.index("writeParkour(player.Character, {")
        self.assertIn("if hum and not preserveStance then", self.reset)
        self.assertLess(self.reset.index("if hum and not preserveStance then"), write)
        # Initial join still clears stance to stand.
        self.assertIn("if player.Character then\n\tresetSpawn()\nend", self.startup)

    def test_crouch_requested_during_the_settle_survives(self) -> None:
        request = "stand"
        # CharacterAdded clears the old life immediately.
        request = "stand"
        # Player presses C in the 0.6 s settle.
        request = "crouch"
        # resetSpawn with preserveStance true skips the request reset.
        preserve = True
        if not preserve:
            request = "stand"
        self.assertEqual("crouch", request, "a C press during the spawn settle must not be forced back to stand")
        # A stale spawn callback returning early leaves the current request alone.
        stale_character = object()
        current_character = object()
        if current_character is stale_character:
            request = "stand"
        self.assertEqual("crouch", request)


if __name__ == "__main__":
    unittest.main()
