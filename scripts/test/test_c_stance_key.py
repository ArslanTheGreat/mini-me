"""Desktop C key: cards no longer use C; C cycles stance stand -> crouch -> prone -> stand.

Source checks only: no Roblox runtime, no place. The Parkour stance rules themselves are covered by
`test_climb_crouch.py`; this file guards the key wiring that calls them.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CLIENT = SRC / "client"
MOVES = CLIENT / "PlayerMoves.luau"
CARDS = CLIENT / "GirlCardsClient.luau"
BAG = CLIENT / "BagClient.luau"


def strip_comments(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


class CKeyStanceTest(unittest.TestCase):
    def setUp(self) -> None:
        self.moves_raw = MOVES.read_text(encoding="utf-8")
        self.moves = strip_comments(self.moves_raw)
        self.cards_raw = CARDS.read_text(encoding="utf-8")
        self.cards = strip_comments(self.cards_raw)

    def test_cards_no_longer_bind_c_and_stay_reachable_from_the_bag(self) -> None:
        self.assertNotIn("Enum.KeyCode.C", self.cards, "C must be removed from the cards page")
        self.assertIn("local function togglePage(on)", self.cards)
        self.assertIn("_G.HG_openCards = togglePage", self.cards)
        self.assertIn("Enum.KeyCode.R", self.cards, "R party rotation stays unchanged")
        self.assertNotIn("Enum.KeyCode.Q", self.cards, "Q belongs to the world TakePrompt only")
        bag = strip_comments(BAG.read_text(encoding="utf-8"))
        self.assertIn("_G.HG_openCards", bag, "bag CARDS slot still opens the page")

    def test_only_player_moves_binds_c(self) -> None:
        self.assertEqual(1, self.moves.count("elseif input.KeyCode == Enum.KeyCode.C then\n\t\tif cKeyHeld"),
                         "one C key-down branch")
        self.assertEqual(1, self.moves.count("elseif input.KeyCode == Enum.KeyCode.C then\n\t\tcKeyHeld = false"),
                         "one C key-up branch")
        for path in sorted(CLIENT.glob("*.luau")):
            if path.name == MOVES.name:
                continue
            code = strip_comments(path.read_text(encoding="utf-8"))
            self.assertNotIn("Enum.KeyCode.C", code, "another client script also listens for C: " + path.name)

    def test_c_cycle_is_stand_crouch_prone_stand(self) -> None:
        match = re.search(r"local STANCE_NEXT = \{([^}]+)\}", self.moves)
        self.assertIsNotNone(match, "missing STANCE_NEXT cycle table")
        mapping = dict(re.findall(r"(\w+) = \"(\w+)\"", match.group(1)))
        self.assertEqual({"stand": "crouch", "crouch": "prone", "prone": "stand"}, mapping)
        cycle_start = self.moves.index("local function cycleStance()")
        cycle_end = self.moves.index("\nend", cycle_start) + len("\nend")
        cycle = self.moves[cycle_start:cycle_end]
        self.assertIn('player:GetAttribute("HG_StanceRequest")', cycle)
        self.assertIn("local nextStance = STANCE_NEXT[current] or \"crouch\"", cycle)
        self.assertIn("return requestStance(nextStance)", cycle)
        self.assertIn('player:SetAttribute("HG_StanceRequest", s)', self.moves)

    def test_c_works_only_with_no_text_box_focused_and_does_not_double_fire(self) -> None:
        self.assertIn("UserInputService:GetFocusedTextBox() == nil", self.moves)
        self.assertIn(
            "elseif input.KeyCode == Enum.KeyCode.C then\n"
            "\t\tif cKeyHeld then\n"
            "\t\t\treturn\n"
            "\t\tend\n"
            "\t\tcKeyHeld = true\n"
            "\t\tif UserInputService:GetFocusedTextBox() == nil then\n"
            "\t\t\tcycleStance()\n"
            "\t\tend",
            self.moves,
        )
        self.assertIn(
            "elseif input.KeyCode == Enum.KeyCode.C then\n"
            "\t\tcKeyHeld = false",
            self.moves,
        )
        raw_start = self.moves_raw.index("-- the real key, held")
        handler = strip_comments(self.moves_raw[raw_start:])
        self.assertIn("if processed then\n\t\treturn\n\tend", handler,
                      "a processed key (chat or UI) must not change stance")
        self.assertIn('requestStance("stand")', self.moves, "respawn returns the stance request to stand")

    def test_no_new_hud_button_and_no_climb_key(self) -> None:
        self.assertNotIn("TextButton", self.moves)
        self.assertNotIn("ImageButton", self.moves)
        self.assertNotIn("CROUCH", self.moves)
        self.assertNotIn("PRONE", self.moves)
        keys = set(re.findall(r"Enum\.KeyCode\.(\w+)", self.moves))
        self.assertEqual({"Space", "ButtonA", "W", "Up", "LeftShift", "RightShift", "C",
                          "LeftControl", "RightControl", "LeftAlt", "RightAlt", "J", "L"}, keys,
                         "only sprint, stance, slide, roll, dash and boost keys are bound; climb stays with no button")


if __name__ == "__main__":
    unittest.main()
