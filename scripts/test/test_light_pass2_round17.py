"""Pass 2 round 17: Lights with NaN, infinite or missing properties were not handled by MoodLight.

Fresh fault (topic 5, Lights with missing properties): the light branch compared d.Brightness
and d.Range directly, so NaN kept its bad value, an infinite value relied on a bare > clamp, a
Light-like instance without those properties raised on the read, and a light under a skipped
model was never visited. MoodLight.capLight now reads and writes under pcall, maps NaN to 0 and
+infinity to the caps, and lights are capped wherever they sit.
"""
from __future__ import annotations

import unittest

from scripts.test import light2_helpers as h

MOOD = h.BETA / "server" / "MoodLight.luau"

PROBE = r"""
local a = inst("PointLight", "HugeLight"); a.Brightness = math.huge; a.Range = math.huge
local b = inst("PointLight", "NanLight"); b.Brightness = 0 / 0; b.Range = 0 / 0
local c = inst("PointLight", "GoodLight"); c.Brightness = 0.9; c.Range = 12
local d = inst("PointLight", "HighLight"); d.Brightness = 2.5; d.Range = 90
local fake = { __inst = true, Name = "FakeLight", Class = "Light", Parent = workspace,
	IsA = function(self, cls) return cls == "Light" end }
ALL[#ALL + 1] = fake
local girls = inst("Model", "DeepWellGirls")
local gpart = part("Core", 0.7, 0.9, 0.85, girls)
local gl = inst("PointLight", "GirlLight", gpart); gl.Brightness = 3.0; gl.Range = 50
MoodLight.start()
want(a.Brightness == 1.6, "infinite brightness must clamp to 1.6, got " .. tostring(a.Brightness))
want(a.Range == 40, "infinite range must clamp to 40, got " .. tostring(a.Range))
want(b.Brightness == 0, "NaN brightness must go to 0, got " .. tostring(b.Brightness))
want(b.Range == 0, "NaN range must go to 0, got " .. tostring(b.Range))
want(c.Brightness == 0.9 and c.Range == 12, "a light inside the cap must not change")
want(d.Brightness == 1.6 and d.Range == 40, "an over-cap light must clamp to 1.6 / 40")
want(gl.Brightness == 1.6 and gl.Range == 40, "a light on a gem girl is still capped")
local lights = workspace:GetAttribute("HG_MoodLights")
want(lights == 4, "four lights must be counted as changed (huge, NaN, high, girl), got " .. tostring(lights))
local errors = workspace:GetAttribute("HG_MoodErrors")
want(errors == 0, "a fake Light with missing properties must not count as an error, got " .. tostring(errors))
print("PASS moodlight capLight")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MoodLightPropertiesTest(unittest.TestCase):
    def test_cap_light_is_pcall_and_finite_safe(self) -> None:
        src = h.text(MOOD)
        self.assertIn("function MoodLight.capLight(", src, "MoodLight.capLight is missing")
        start = src.index("function MoodLight.capLight(")
        block = src[start:src.index("\nend", start)]
        self.assertIn("pcall(function()", block, "capLight does not read or write under pcall")
        self.assertIn("~= b", block, "capLight has no NaN guard on Brightness")
        self.assertIn("~= r", block, "capLight has no NaN guard on Range")

    def test_behaviour_in_luau(self) -> None:
        if not h.luau_binary():
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        code, output = h.run_luau(h.moodlight_spec(PROBE))
        self.assertEqual(0, code, output)
        self.assertIn("PASS moodlight capLight", output)


if __name__ == "__main__":
    unittest.main()
