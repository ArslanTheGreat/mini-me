"""Pass 3 round 6: the town lion is not mistaken for a player who shares its name."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
LIFE = SRC / "server" / "CreatureLife.luau"
SHELLS = SRC / "server" / "CreatureShells.luau"


def strip_comments(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


class MapPass3Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.life_raw = LIFE.read_text(encoding="utf-8")
        self.shells_raw = SHELLS.read_text(encoding="utf-8")
        self.life = strip_comments(self.life_raw)
        self.shells = strip_comments(self.shells_raw)

    def test_name_equality_is_gone_from_both_player_guards(self) -> None:
        for name, code in (("CreatureLife", self.life), ("CreatureShells", self.shells)):
            self.assertNotIn("player.Name == model.Name", code,
                             f"{name} still rejects a creature that shares a player's name")
        for phrase in ("Players:GetPlayerFromCharacter(model)", "local hum = model:FindFirstChildOfClass(\"Humanoid\")",
                       "if hum and hum.Player then", "if player.Character == model then"):
            self.assertIn(phrase, self.life)
            self.assertIn(phrase, self.shells)

    def test_town_lion_and_player_character_are_told_apart(self) -> None:
        # Mirror the fixed guard: ownership is identity, so the player's rig is refused and the
        # separate model named Mundane_Lion (the town lion) is accepted.
        player_char = {"name": "Mundane_Lion", "kind": "character"}
        lion = {"name": "Mundane_Lion", "kind": "creature"}

        class Players:
            def __init__(self, char):
                self.char = char

            def GetPlayerFromCharacter(self, model):
                return "owner" if model is self.char else None

            def GetPlayers(self):
                return [type("P", (), {"Name": "Mundane_Lion", "Character": self.char})()]

        def belongs_to_player(model, players):
            if players.GetPlayerFromCharacter(model):
                return True
            hum = model.get("humanoid")
            if hum and hum.get("Player"):
                return True
            for player in players.GetPlayers():
                if player.Character is model:
                    return True
            return False

        owners = Players(player_char)
        self.assertTrue(belongs_to_player(player_char, owners), "the player's own rig is never a creature")
        self.assertFalse(belongs_to_player(lion, owners), "the town lion shares a name, not an owner")
        # The old name rule would have skipped the lion; this is the real fault this round fixes.
        self.assertNotIn("player.Name == model.Name", self.life)

    def test_both_walk_and_shell_paths_keep_their_guards_and_town_lion_row(self) -> None:
        collect = self.life[self.life.index("local function collect()"):
                            self.life.index("local function step(entry, dt, now)")]
        rig = self.life[self.life.index("local function prepareRig(model)"):
                        self.life.index("local function callSound(model, anchor)")]
        self.assertIn("belongsToPlayer(model)", collect)
        self.assertIn("belongsToPlayer(model)", rig)
        shell_start = self.shells[self.shells.index("function Shells.start()"):]
        self.assertIn("not ownedByPlayer(m)", shell_start)
        self.assertIn('model:SetAttribute("HG_Kind", kindName)', collect)
        self.assertIn("Mundane_Lion = { speed = 6, range = 16, lift = 0.0 }", self.life)
        self.assertIn("Mundane_Lion = true", self.shells)


if __name__ == "__main__":
    unittest.main()
