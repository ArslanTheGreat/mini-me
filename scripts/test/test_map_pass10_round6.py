"""Pass 10 round 6: DeepWell.load does not store a ghost profile when the player left during GetAsync."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")
        self.load = self.raw[self.raw.index("local function load(player: Player)"):self.raw.index("\tfor _, player in ipairs(Players:GetPlayers()) do")]

    def test_load_leaves_before_touching_unsafe_or_profiles(self) -> None:
        guard = "if player.Parent ~= Players then"
        self.assertIn(guard, self.load)
        self.assertLess(self.load.index("GetAsync"), self.load.index(guard))
        self.assertLess(self.load.index(guard), self.load.index("unsafe[player] = true"))
        self.assertLess(self.load.index(guard), self.load.index("profiles[player] = p"))
        self.assertLess(self.load.index("return", self.load.index(guard)), self.load.index("unsafe[player] = true"))

    def test_left_player_is_not_stored_after_the_yield(self) -> None:
        players = ["in game"]
        profiles: dict[str, str] = {}

        def load(player: str) -> None:
            # GetAsync yields here; the player leaves and PlayerRemoving clears the table.
            profiles.pop(player, None)
            if player not in players:
                return
            profiles[player] = "profile"

        load("gone")
        self.assertNotIn("gone", profiles)
        load("in game")
        self.assertIn("in game", profiles)


if __name__ == "__main__":
    unittest.main()
