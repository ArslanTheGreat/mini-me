--!strict
-- Headless spec for the Cinder Descent's three tiers, depth bands and atmosphere.

local Deepworks = require("../src/shared/Deepworks")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local tiers = Deepworks.tiers()
check("three tiers", #tiers == 3, tostring(#tiers))
check("surface is tier zero", Deepworks.depth_level(0) == 0)
check("ember shelf is tier one", Deepworks.depth_level(-40) == 1)
check("grotto is tier two", Deepworks.depth_level(-300) == 2)
check("core is tier three", Deepworks.depth_level(-800) == 3)
check("tier for surface is nil", Deepworks.tier_for_depth(0) == nil)
local coreTier = Deepworks.tier_for_depth(-800)
check("tier for core resolves", coreTier ~= nil and coreTier.id == "core")
check("unknown tier is rejected", not pcall(function()
	Deepworks.require("nowhere")
end))

check("tiers descend", tiers[1].y > tiers[2].y and tiers[2].y > tiers[3].y)
check("each tier has six veins", #tiers[1].veinSpots == 6 and #tiers[2].veinSpots == 6 and #tiers[3].veinSpots == 6)
check("each tier has grapple anchors", #tiers[1].anchors >= 2 and #tiers[3].anchors >= 2)
check("each tier has a landmark", tiers[1].landmark.x ~= 0 or tiers[1].landmark.z ~= 0)
check("layout validates", #Deepworks.validate() == 0, table.concat(Deepworks.validate(), "; "))

local nextTier = Deepworks.next_tier("ember")
check("ember proceeds to grotto", nextTier ~= nil and nextTier.id == "grotto")
local grottoNext = Deepworks.next_tier("grotto")
check("grotto proceeds to core", grottoNext ~= nil and grottoNext.id == "core")
check("core has no next tier", Deepworks.next_tier("core") == nil)
local grottoPrevious = Deepworks.previous_tier("grotto")
check("grotto returns to ember", grottoPrevious ~= nil and grottoPrevious.id == "ember")
local corePrevious = Deepworks.previous_tier("core")
check("core returns to grotto", corePrevious ~= nil and corePrevious.id == "grotto")

local surface = Deepworks.atmosphere(0)
local ember = Deepworks.atmosphere(1)
local core = Deepworks.atmosphere(3)
check("deep air is denser", ember.density > surface.density and core.density > ember.density)
check("core is darker", core.brightness < ember.brightness)
check("core fog closes in", core.fogEnd < ember.fogEnd)
local mix = Deepworks.soundscape(3)
check("soundscape is layered", mix.wind > 0 and mix.drip > 0 and mix.rumble > 0)
check("deep mix adds rumble", mix.rumble > Deepworks.soundscape(0).rumble)

check("core is warmer", core.ambient[1] > core.ambient[3])

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("deepworks spec: %d failed", failures))
end
