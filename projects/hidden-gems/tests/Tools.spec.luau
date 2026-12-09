--!strict
-- Headless spec for tool progression and the drill/scanner/charge tuning.

local Tools = require("../src/shared/ToolCatalog")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local tiers = Tools.pickaxe_tiers()
check("five pickaxe tiers", #tiers == 5, tostring(#tiers))
check("starter tier is stone", Tools.pickaxe_tier(1).id == "stone")
check("level two is still stone", Tools.pickaxe_tier(2).id == "stone")
check("level three is steel", Tools.pickaxe_tier(3).id == "steel")
check("level six is titanium", Tools.pickaxe_tier(6).id == "titanium")
check("level nine is obsidian", Tools.pickaxe_tier(9).id == "obsidian")
check("level twelve is void", Tools.pickaxe_tier(12).id == "void")
check("tier damage rises", Tools.pickaxe_tier(12).damage > Tools.pickaxe_tier(1).damage)
local nextTier = Tools.next_pickaxe_tier(1)
check("next tier is reported", nextTier ~= nil and nextTier.id == "steel")
check("max tier has no next", Tools.next_pickaxe_tier(20) == nil)

local bands = Tools.pickaxe_grip_bands()
check("three grip bands", #bands == 3, tostring(#bands))
check("grip bands ascend", bands[1] < bands[2] and bands[2] < bands[3])
check(
	"grip band spacing is even",
	math.abs((bands[2] - bands[1]) - (bands[3] - bands[2])) < 0.001
)
check("grip bands straddle the grip point", bands[1] < -0.35 and bands[3] > -0.35)
check("void core is larger than the stone core", Tools.pickaxe_core_size("void") > Tools.pickaxe_core_size("stone"))
local seenCores: { [string]: boolean } = {}
local uniqueCores = 0
for _, tier in tiers do
	check("tier " .. tier.id .. " has a core colour", #tier.core == 3, tostring(#tier.core))
	local key = string.format("%d-%d-%d", tier.core[1], tier.core[2], tier.core[3])
	if not seenCores[key] then
		seenCores[key] = true
		uniqueCores += 1
	end
end
check("five pickaxe core colours are distinct", uniqueCores == 5, tostring(uniqueCores))

local starter = Tools.unlocked(1)
check("starter unlocks nothing extra", #starter == 0, tostring(#starter))
check("level two unlocks lantern", Tools.is_unlocked("lantern", 2))
check("level three unlocks scanner", Tools.is_unlocked("scanner", 3))
check("level four unlocks drill and flare", Tools.is_unlocked("drill", 4) and Tools.is_unlocked("flare", 4))
check("level five unlocks charge", Tools.is_unlocked("charge", 5))
check("level six unlocks grapple", Tools.is_unlocked("grapple", 6))
check("level five has five tools", #Tools.unlocked(5) == 5, tostring(#Tools.unlocked(5)))

local drill = Tools.require("drill")
check("drill is continuous", drill.mineSpeed > 2)
check("scanner has range", Tools.require("scanner").areaOfEffect >= 50)
check("charge has a radius", Tools.require("charge").areaOfEffect > 0)
check("grapple has a range", Tools.require("grapple").areaOfEffect > 60)
check("unknown tool is rejected", not pcall(function()
	Tools.require("not-a-tool")
end))

check("deep descent requires level eight", Tools.deep_requirement() == 8)
check("deep is closed at level seven", not Tools.can_enter_deep(7))
check("deep is open at level eight", Tools.can_enter_deep(8))
check("drill ticks are fast", Tools.drill_interval() < 0.3)
check("drill heat cap is bounded", Tools.drill_heat_cap() > Tools.drill_heat_per_tick())
check("scanner starts at epic", Tools.scanner_min_rarity() == "Epic")
check("charge fuse is two seconds", Tools.charge_fuse() == 2)
check("flare has a server cooldown", Tools.cooldown("flare") >= 3)
check("unknown tools have a safe default cooldown", Tools.cooldown("not-a-tool") > 0)
check("rarity ranks ascend", Tools.rarity_value("Legendary") > Tools.rarity_value("Epic"))

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("tools spec: %d failed", failures))
end
