"""Round 9 audit guards: GirlCompanions builds cards once, draws art once and stops when hidden.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
COMPANIONS = CLIENT / "GirlCompanions.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class Round9Audit(unittest.TestCase):
    def test_art_is_drawn_once_on_refresh_not_in_make_card(self) -> None:
        text = read(COMPANIONS)
        self.assertEqual(1, text.count("CardArt.draw("), "one art draw path, only when the card signature changes")
        make_card = text[text.index("local function makeCard"):text.index("local OFFSETS")]
        self.assertNotIn("CardArt.draw", make_card)
        refresh = text[text.index("local function refreshCardArt"):text.index("local function refresh()")]
        self.assertIn("if sig ~= c.sig then", refresh)
        self.assertIn("c.sig = sig", refresh)

    def test_cards_rebuild_only_when_party_changes(self) -> None:
        text = read(COMPANIONS)
        for phrase in ("local lastParty = \"\"", "local key = table.concat(state.party or {}, \",\")",
                       "if key ~= lastParty or #cards == 0 then",
                       "lastParty = table.concat(state.party or {}, \",\")"):
            self.assertIn(phrase, text)
        # Pass 11 round 20: refresh calls State once then redraw(); redraw owns the rebuild.
        redraw = text[text.index("local function redraw()"):text.index("local function refresh()")]
        self.assertIn("rebuildCards()", redraw)
        self.assertEqual(1, redraw.count("rebuildCards()"))
        refresh = text[text.index("local function refresh()"):text.index("UserInputService.InputBegan")]
        self.assertIn("redraw()", refresh)
        self.assertEqual(1, refresh.count("StateFn:InvokeServer()"))

    def test_smoothed_is_keyed_by_slot_and_cleared_on_rebuild(self) -> None:
        text = read(COMPANIONS)
        self.assertIn("local smoothed = {}", text)
        self.assertIn("smoothed[c.slot]", text)
        self.assertNotIn("smoothed[c]", text)
        rebuild = text[text.index("local function rebuildCards"):text.index("local function refreshCardArt")]
        self.assertIn("table.clear(smoothed)", rebuild)

    def test_animation_stops_when_hidden_and_b_ignores_text_boxes(self) -> None:
        text = read(COMPANIONS)
        loop = text[text.index("RunService.RenderStepped:Connect"):]
        self.assertIn("if not cardsOn then\n\t\t\treturn\n\t\tend", loop)
        self.assertIn("if not r then\n\t\t\treturn\n\t\tend", loop)
        self.assertIn("UserInputService:GetFocusedTextBox() ~= nil", text)


if __name__ == "__main__":
    unittest.main()
