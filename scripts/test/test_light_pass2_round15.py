"""Pass 2 round 15: one bad instance could stop the whole MoodLight pass, and nil strings crashed tone().

Fresh fault (topic 5, nil or non-part instances): the scan loop called d:IsA and d.Color with no
guard, so a non-instance entry or an instance whose property read throws ended the pass before
the rest of the map was toned; MoodLight.tone(nil) or tone("x") read c.R on a non-colour. The
loop now skips non-instances, wraps each item in pcall and counts errors in HG_MoodErrors; tone()
returns a non-colour back unchanged.
"""
from __future__ import annotations

import unittest

from scripts.test import light2_helpers as h

MOOD = h.BETA / "server" / "MoodLight.luau"

PROBE = r"""
local wall = part("Wall", 200 / 255, 200 / 255, 200 / 255)
ALL[#ALL + 1] = "not an instance"
ALL[#ALL + 1] = 42
local broken = { __inst = true, Name = "Broken", Parent = workspace,
	IsA = function() error("boom") end }
ALL[#ALL + 1] = broken
local counts = MoodLight.scan()
want(counts.errors == 1, "one broken instance must be counted as an error, got " .. tostring(counts.errors))
want(counts.parts == 1, "the wall must still be toned after a broken instance, got " .. tostring(counts.parts))
want(workspace:GetAttribute("HG_MoodErrors") == 1, "HG_MoodErrors must be set")
local wl = 0.2126 * wall.Color.R + 0.7152 * wall.Color.G + 0.0722 * wall.Color.B
want(wl <= 0.6001, "wall luma " .. tostring(wl) .. " must be under 0.60")
want(MoodLight.tone(nil) == nil, "tone(nil) must return nil")
want(MoodLight.tone("x") == "x", "tone on a string must return it unchanged")
want(MoodLight.tone(5) == 5, "tone on a number must return it unchanged")
local c = colour(1, 1, 1)
local t = MoodLight.tone(c)
want(near(0.2126 * t.R + 0.7152 * t.G + 0.0722 * t.B, 0.60), "tone(white) must land on 0.60")
print("PASS moodlight bad instances")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MoodLightBadInstanceTest(unittest.TestCase):
    def test_scan_guards_each_instance(self) -> None:
        src = h.text(MOOD)
        self.assertIn("typeof(d) ~= \"Instance\"", src, "the scan does not skip non-instances")
        self.assertIn("local ok = pcall(function()", src, "the scan loop is not wrapped in pcall")
        self.assertIn("errors += 1", src, "scan errors are not counted")
        self.assertIn('"HG_MoodErrors"', src, "HG_MoodErrors attribute is missing")

    def test_tone_guards_non_colours(self) -> None:
        src = h.text(MOOD)
        self.assertIn('typeof(c) ~= "Color3"', src, "tone() does not guard a non-Colour3 argument")

    def test_behaviour_in_luau(self) -> None:
        if not h.luau_binary():
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        code, output = h.run_luau(h.moodlight_spec(PROBE))
        self.assertEqual(0, code, output)
        self.assertIn("PASS moodlight bad instances", output)


if __name__ == "__main__":
    unittest.main()
