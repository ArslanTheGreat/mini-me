"""Pass 2 round 18: a respawn or rebuilt map could not be re-scanned without restarting the server.

Fresh fault (topic 5, re-run on respawn): start() only ran one pass and returned early on every
call after, so a second scan was impossible. MoodLight.scan() now holds the pass and returns its
counts; refresh() re-runs it for a respawn or a rebuilt map and never double counts; a second
start() stays a no-op through the HG_MoodLight attribute.
"""
from __future__ import annotations

import unittest

from scripts.test import light2_helpers as h

MOOD = h.BETA / "server" / "MoodLight.luau"

PROBE = r"""
local wall = part("Wall", 0.95, 0.95, 0.95)
local first = MoodLight.start()
want(type(first) == "table" and first.parts == 1, "start() must return the first scan counts")
want(workspace:GetAttribute("HG_MoodLight") == true, "start() must set HG_MoodLight")
local again = MoodLight.start()
want(again == nil, "a second start() must be a no-op through the attribute guard")
local ch = inst("Model", "Character")
inst("Humanoid", "Humanoid", ch)
local skin = part("Head", 0.95, 0.90, 0.85, ch)
local respawnWall = part("Wall2", 0.98, 0.98, 0.98)
local second = MoodLight.refresh()
want(type(second) == "table", "refresh() must return counts")
want(second.parts == 1, "refresh() must tone only the new bright map part, got " .. tostring(second.parts))
local wl = 0.2126 * respawnWall.Color.R + 0.7152 * respawnWall.Color.G + 0.0722 * respawnWall.Color.B
want(wl <= 0.6001, "the new bright wall must be toned by refresh()")
want(near(skin.Color.R, 0.95) and near(skin.Color.G, 0.90), "a respawned character skin must stay untouched")
want(workspace:GetAttribute("HG_MoodParts") == 1, "HG_MoodParts must show the last scan count")
local third = MoodLight.refresh()
want(third.parts == 0, "a second refresh() must count 0 changed parts, got " .. tostring(third.parts))
print("PASS moodlight rerun")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MoodLightRerunTest(unittest.TestCase):
    def test_scan_and_refresh_exist(self) -> None:
        src = h.text(MOOD)
        self.assertIn("function MoodLight.scan()", src, "MoodLight.scan is missing")
        self.assertIn("function MoodLight.refresh()", src, "MoodLight.refresh is missing")
        start = src[src.index("function MoodLight.start()"):]
        self.assertIn("MoodLight.scan()", start, "start() does not call scan()")
        self.assertIn("if workspace:GetAttribute(MoodLight.ATTRIBUTE) then", start, "the idempotent guard must stay")

    def test_behaviour_in_luau(self) -> None:
        if not h.luau_binary():
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        code, output = h.run_luau(h.moodlight_spec(PROBE))
        self.assertEqual(0, code, output)
        self.assertIn("PASS moodlight rerun", output)


if __name__ == "__main__":
    unittest.main()
