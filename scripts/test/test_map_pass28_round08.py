"""Map audit pass 28 round 8: TravelDoors.say sets attributes on a non-Instance player and raw text (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round8(unittest.TestCase):
    def test_say_player_and_text_guard(self) -> None:
        for raw in pair("TravelDoors"):
            block = raw[raw.index("local function say"):raw.index("local function optionsFor")]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertIn('local note = if type(text) == "string" then text else tostring(text)', block)
            self.assertIn('Save.toast(player, note)', block)
            self.assertIn('player:SetAttribute("BETA_TravelNote", note)', block)


if __name__ == "__main__":
    unittest.main()
