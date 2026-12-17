"""Pass 2 round 13: MoodLight's allowlist matched substrings, so "Scoreboard" counted as a gem core.

Fresh fault (topic 5, gems and effects): allowed(name) used string.find on the raw lower-case
name, so any map part whose name merely contained "core", "beam", "glow" or "flash" was treated
as a gem/effect and never toned. The allowlist now matches whole words and phrases, with camel
case split into words (RushCore, PortalGlow, FoamBand still match; Scoreboard, Encore, Mouth lamp
and Lantern do not).
"""
from __future__ import annotations

import re
import unittest

from scripts.test import light2_helpers as h

MOOD = h.BETA / "server" / "MoodLight.luau"
MOOD_MAP = h.MAP / "Server" / "MoodLight.luau"

PROBE = r"""
local ML = MoodLight
want(type(ML.allowed) == "function", "MoodLight.allowed must be public")
want(type(ML.words) == "function", "MoodLight.words must be public")
want(ML.allowed("Core"), "Core is a gem core and must stay bright")
want(ML.allowed("RushCore"), "RushCore is a carried gem core and must stay bright")
want(ML.allowed("Crack glow"), "Crack glow is an effect and must stay bright")
want(ML.allowed("PortalGlow"), "PortalGlow is an effect and must stay bright")
want(ML.allowed("FoamBand"), "FoamBand is a water effect and must stay bright")
want(ML.allowed("WashLine"), "WashLine is a water effect and must stay bright")
want(ML.allowed("SplashRing"), "SplashRing is a water effect and must stay bright")
want(ML.allowed("Glow gem"), "Glow gem is a gem and must stay bright")
want(ML.allowed("Gear_helm_crest"), "a gem girl crest must stay bright")
want(ML.allowed("Crystal in crate"), "a crystal must stay bright")
want(ML.allowed("Rift"), "a rift is an effect and must stay bright")
want(not ML.allowed("Scoreboard"), "Scoreboard contains core as a substring only, not a word")
want(not ML.allowed("Encore"), "Encore must not match core")
want(not ML.allowed("Mouth lamp"), "Mouth lamp is a map lamp, not a gem")
want(not ML.allowed("Lantern"), "Lantern is a map lamp, not a gem")
want(not ML.allowed("Shaft lantern"), "Shaft lantern is a map lamp, not a gem")
want(not ML.allowed("Wall"), "a plain wall is a map part")
want(not ML.allowed(""), "an empty name is not a gem")
want(not ML.allowed(nil), "a nil name is not a gem")
print("PASS moodlight allowlist words")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MoodLightAllowlistTest(unittest.TestCase):
    def test_source_matches_whole_words_not_substrings(self) -> None:
        src = h.text(MOOD)
        self.assertIn("function MoodLight.words(", src, "MoodLight.words is missing")
        self.assertIn("function MoodLight.allowed(", src, "MoodLight.allowed is missing")
        self.assertNotIn("string.find(n, word, 1, true)", src, "the raw substring matcher is still there")
        self.assertIn("(%l)(%u)", src, "camel case is not split into words")

    def test_behaviour_in_luau(self) -> None:
        if not h.luau_binary():
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        code, output = h.run_luau(h.moodlight_spec(PROBE))
        self.assertEqual(0, code, output)
        self.assertIn("PASS moodlight allowlist words", output)

    def test_both_copies_match(self) -> None:
        self.assertEqual(h.text(MOOD_MAP), h.text(MOOD), "MoodLight map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
