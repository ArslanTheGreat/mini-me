"""Pass 2 round 19: gems, shards, effects, gem cards and gem girls must never be dimmed.

Fresh fault check (topic 5, gems and effects never dimmed): after the allowlist and skip changes
this round proves the whole set in one Luau run: gem cores and crystals, the crack/beam/glow
effects, gem girls, gem cards and cast rigs keep their colour and Neon; only plain map parts tone.
"""
from __future__ import annotations

import unittest

from scripts.test import light2_helpers as h

PROBE = r"""
local core = part("Core", 0.9, 0.95, 1.0); core.Material = "Neon"
local rush = part("RushCore", 1.0, 0.78, 0.43); rush.Material = "Neon"
local crack = part("Crack glow", 0.75, 0.80, 0.83); crack.Material = "Neon"
local beam = part("Portal beam", 0.8, 0.7, 1.0); beam.Material = "Neon"
local gem = part("Glow gem", 0.9, 0.5, 0.8); gem.Material = "Neon"
local crystal = part("Crystal in crate", 0.47, 0.88, 0.90); crystal.Material = "Neon"
local shade = part("Shard", 0.7, 0.85, 0.95); shade.Material = "Neon"
local girls = inst("Model", "DeepWellGirls")
local gcore = part("Core", 0.9, 0.95, 1.0, girls); gcore.Material = "Neon"
local cards = inst("Model", "GirlCards")
local card = part("Card", 0.98, 0.97, 0.95, cards)
local rigs = inst("Model", "HG_CastRigs")
local rig = part("Robe", 0.95, 0.92, 0.88, rigs)
local wall = part("Wall", 0.95, 0.95, 0.95)
MoodLight.start()
local kept = {
	{ core, "Core" }, { rush, "RushCore" }, { crack, "Crack glow" }, { beam, "Portal beam" },
	{ gem, "Glow gem" }, { crystal, "Crystal in crate" }, { shade, "Shard" },
	{ gcore, "girl Core" }, { card, "gem card" }, { rig, "cast rig" },
}
local originals = { 0.9, 0.43, 0.75, 0.7, 0.5, 47 / 255, 0.7, 0.9, 0.98, 0.95 }
for i, pair in ipairs(kept) do
	local p = pair[1]
	want(p.Material == "Neon" or pair[2] == "gem card" or pair[2] == "cast rig", pair[2] .. " lost its Neon")
	local l = 0.2126 * p.Color.R + 0.7152 * p.Color.G + 0.0722 * p.Color.B
	want(l >= 0.6005, pair[2] .. " was dimmed to " .. tostring(l))
end
want(near(core.Color.R, 0.9), "Core colour changed")
want(near(gem.Color.R, 0.9), "Glow gem colour changed")
want(near(crystal.Color.G, 0.88), "Crystal colour changed")
want(wall.Color.R <= 0.6001, "a plain wall must still be toned")
local recount = MoodLight.scan()
want(recount.parts == 0 and recount.neon == 0, "a second scan must not dim or count gems and effects")
print("PASS moodlight gems kept")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MoodLightGemsKeptTest(unittest.TestCase):
    def test_behaviour_in_luau(self) -> None:
        if not h.luau_binary():
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        code, output = h.run_luau(h.moodlight_spec(PROBE))
        self.assertEqual(0, code, output)
        self.assertIn("PASS moodlight gems kept", output)

    def test_allow_and_skip_lists_hold(self) -> None:
        src = h.text(h.BETA / "server" / "MoodLight.luau")
        for word in ("gem", "crystal", "shard", "core", "crack glow", "rift", "blade", "portal beam"):
            self.assertIn(f'"{word}"', src, f"allowlist missing {word}")
        for word in ("DeepWellGirls", "GirlCards", "HG_CastRigs"):
            self.assertIn(word, src, f"skip list missing {word}")


if __name__ == "__main__":
    unittest.main()
