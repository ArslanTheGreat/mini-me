"""Pass 9 round 18: TravelDoorsClient shows the per-player travel note before the shared message."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TravelDoorsClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.wording = self.raw[self.raw.index("local function wording(): string"):self.raw.index("local currentLine = nil")]

    def test_wording_reads_the_player_note_first(self) -> None:
        self.assertIn('local note = player:GetAttribute("BETA_TravelNote")', self.wording)
        self.assertIn('if type(note) == "string" and note ~= "" then', self.wording)
        self.assertIn("return note", self.wording)
        self.assertLess(self.wording.index("BETA_TravelNote"), self.wording.index('holder:GetAttribute("TravelMessage")'))

    def test_holder_message_and_fallback_remain(self) -> None:
        for phrase in (
            'local holder = workspace:FindFirstChild("HG_TravelDoors")',
            'local text = holder and holder:GetAttribute("TravelMessage")',
            'if type(text) == "string" and text ~= "" then',
            "return text",
            "return FALLBACK",
        ):
            self.assertIn(phrase, self.wording, phrase)
        self.assertLess(self.wording.index("return note"), self.wording.index('local holder = workspace'))

    def test_wording_priority_simulation(self) -> None:
        fallback = "This route is not open yet."

        def wording(note, message):
            if isinstance(note, str) and note != "":
                return note
            if isinstance(message, str) and message != "":
                return message
            return fallback

        self.assertEqual("saving is off here", wording("saving is off here", "This route is not open yet."))
        self.assertEqual("This route is not open yet.", wording(None, "This route is not open yet."))
        self.assertEqual("door message", wording("", "door message"))
        self.assertEqual(fallback, wording(None, None))


if __name__ == "__main__":
    unittest.main()
