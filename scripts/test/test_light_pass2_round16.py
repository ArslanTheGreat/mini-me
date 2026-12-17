"""Pass 2 round 16: already-dim parts near the cap were rewritten and counted on every scan.

Fresh fault (topic 5, already-dim parts): tone() compared with a strict ">" on the 0.60 cap, so a
part at 0.6002 was rescaled by a hair and counted as changed on every pass. tone() now keeps a
small epsilon (0.0005), leaves already-dim parts untouched and a second scan counts nothing.
"""
from __future__ import annotations

import unittest

from scripts.test import light2_helpers as h

MOOD = h.BETA / "server" / "MoodLight.luau"

PROBE = r"""
local dim = part("Dim", 0.60, 0.60, 0.60)
local edge = part("Edge", 0.6002, 0.6002, 0.6002)
local hot = part("Hot", 0.9, 0.9, 0.9)
local first = MoodLight.scan()
want(first.parts == 1, "only the hot part should be toned, got " .. tostring(first.parts))
want(near(dim.Color.R, 0.60), "an already-dim part must not be rewritten")
want(near(edge.Color.R, 0.6002), "a part inside the luma epsilon must not be rewritten")
want(near(hot.Color.R, 0.60), "the hot part must land on 0.60, got " .. tostring(hot.Color.R))
local second = MoodLight.scan()
want(second.parts == 0, "a second scan must count 0 changed parts, got " .. tostring(second.parts))
want(second.neon == 0 and second.shiny == 0 and second.lights == 0, "a second scan must change nothing")
want(workspace:GetAttribute("HG_MoodParts") == 0, "HG_MoodParts must show the last scan count")
print("PASS moodlight dim epsilon")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MoodLightAlreadyDimTest(unittest.TestCase):
    def test_epsilon_constant_and_tone_guard(self) -> None:
        src = h.text(MOOD)
        self.assertIn("MoodLight.LUMA_EPSILON = 0.0005", src, "the luma epsilon constant is missing")
        self.assertIn("MoodLight.MAX_LUMA + MoodLight.LUMA_EPSILON", src, "tone() does not use the epsilon")

    def test_behaviour_in_luau(self) -> None:
        if not h.luau_binary():
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        code, output = h.run_luau(h.moodlight_spec(PROBE))
        self.assertEqual(0, code, output)
        self.assertIn("PASS moodlight dim epsilon", output)


if __name__ == "__main__":
    unittest.main()
