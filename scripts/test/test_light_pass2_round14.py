"""Pass 2 round 14: a white speech board and a white lantern on an NPC were skipped by MoodLight.

Fresh fault (topic 5, characters): skipped() skips every part under a Model with a Humanoid, so
the People NPC BubbleBoard (252,248,238, luma 0.97) and their held Lantern (255,200,120, Neon)
never got toned at runtime. Character skin and clothes still stay untouched, but a short ALWAYS
list now lets prop boards and held lanterns through the cap pass.
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

MOOD = h.BETA / "server" / "MoodLight.luau"

PROBE = r"""
local npc = inst("Model", "Person_shopkeeper")
inst("Humanoid", "Humanoid", npc)
local head = part("Head", 232 / 255, 196 / 255, 168 / 255, npc)
local body = part("Body", 200 / 255, 150 / 255, 120 / 255, npc)
local bubble = part("BubbleBoard", 252 / 255, 248 / 255, 238 / 255, npc)
local lantern = part("Lantern", 255 / 255, 200 / 255, 120 / 255, npc)
lantern.Material = "Neon"
MoodLight.start()
want(near(head.Color.R, 232 / 255) and near(head.Color.G, 196 / 255), "character skin must not be toned")
want(near(body.Color.R, 200 / 255), "character clothes must not be toned")
want(head.Material ~= "Glass", "character part material must not change")
local bl = 0.2126 * bubble.Color.R + 0.7152 * bubble.Color.G + 0.0722 * bubble.Color.B
want(bl <= 0.6001, "BubbleBoard luma " .. tostring(bl) .. " must be under 0.60")
local ll = 0.2126 * lantern.Color.R + 0.7152 * lantern.Color.G + 0.0722 * lantern.Color.B
want(ll <= 0.6001, "held Lantern luma " .. tostring(ll) .. " must be under 0.60")
want(lantern.Material == "Glass", "held Lantern must be Glass, not Neon")
want(workspace:GetAttribute("HG_MoodParts") == 2, "two character props must be counted, got " .. tostring(workspace:GetAttribute("HG_MoodParts")))
want(workspace:GetAttribute("HG_MoodNeon") == 1, "one Neon prop must be counted, got " .. tostring(workspace:GetAttribute("HG_MoodNeon")))
print("PASS moodlight always props")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MoodLightCharacterPropsTest(unittest.TestCase):
    def test_always_list_names_the_prop_boards_and_lanterns(self) -> None:
        src = h.text(MOOD)
        block = src[src.index("MoodLight.ALWAYS = {"):]
        block = block[:block.index("\n}")]
        for word in ("BubbleBoard", "Lantern"):
            self.assertIn(f'"{word}"', block, f"ALWAYS list is missing {word}")
        self.assertIn("MoodLight.always(d.Name)", src, "the scan does not consult the ALWAYS list")
        self.assertIn("Humanoid", src, "the character skip must stay")

    def test_behaviour_in_luau(self) -> None:
        if not h.luau_binary():
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        code, output = h.run_luau(h.moodlight_spec(PROBE))
        self.assertEqual(0, code, output)
        self.assertIn("PASS moodlight always props", output)


if __name__ == "__main__":
    unittest.main()
