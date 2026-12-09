--!strict
-- Headless checks for the v58 Abyssal Forge contracts. These are pure data rules; the
-- Roblox geometry and survival loop are exercised by the live inspector.

local Abyss = require("../src/shared/Abyss")

local failures = 0
local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local problems = Abyss.validate()
check("authored abyss data validates", #problems == 0, table.concat(problems, "; "))
check("six depth bands", #Abyss.zones() == 6, tostring(#Abyss.zones()))
check("twelve marine seams", #Abyss.marine_veins() == 12, tostring(#Abyss.marine_veins()))
check("six Ignis seams", #Abyss.ignis_veins() == 6, tostring(#Abyss.ignis_veins()))
check("eight NPCs", #Abyss.npcs() == 8, tostring(#Abyss.npcs()))

-- The bands are continuous: every metre below the surface belongs to exactly one zone,
-- except the surface itself and the authored seabed.
local function zone_id(y: number): string
	local zone = Abyss.zone_at(y)
	return if zone then zone.id else "none"
end
check("surface has no abyss zone", zone_id(0) == "none")
check("reef starts at two metres", zone_id(-2) == "reef")
check("reef/kelp boundary", zone_id(-60) == "kelp")
check("kelp/twilight boundary", zone_id(-180) == "twilight")
check("twilight/ruins boundary", zone_id(-380) == "ruins")
check("ruins/trench boundary", zone_id(-620) == "trench")
check("trench/vent boundary", zone_id(-920) == "vent")
check("the seabed is not a swim zone", zone_id(-1080) == "none")

-- Gear is a strict ladder. Buying at the top must not sell the same tier again.
local next0 = Abyss.next_gear(0)
local next2 = Abyss.next_gear(2)
check("tier zero offers Mk II", next0 ~= nil and next0.level == 1 and next0.cost == 450)
check("tier two offers Mk IV", next2 ~= nil and next2.level == 3 and next2.cost == 4500)
check("tier three has no next purchase", Abyss.next_gear(3) == nil)
check("Mk I oxygen", Abyss.oxygen_for(0) == 75, tostring(Abyss.oxygen_for(0)))
check("Mk IV oxygen", Abyss.oxygen_for(3) == 240, tostring(Abyss.oxygen_for(3)))
check("Mk I rating", Abyss.rating_for(0) == 120, tostring(Abyss.rating_for(0)))
check("Mk IV reaches the vents", Abyss.rating_for(3) >= 1080)
check("pressure equals depth", Abyss.pressure_at(-760) == 760, tostring(Abyss.pressure_at(-760)))

local reef = Abyss.gem_for("reef", 0.1)
local reefRare = Abyss.gem_for("reef", 0.7)
local reefCrown = Abyss.gem_for("reef", 0.95)
check("common marine gem", reef.name == "Sunlit Reef Pearl" and reef.rarity == "Common")
check("rare marine gem", reefRare.name == "Sunlit Reef Shard" and reefRare.rarity == "Rare")
check("legendary marine gem", reefCrown.name == "Abyssal Crown reef" and reefCrown.rarity == "Legendary")
check("marine names are filtered", Abyss.is_marine_gem("Sunlit Reef Pearl") and not Abyss.is_marine_gem("bogus"))
check("Ignis names are filtered", Abyss.is_ignis_gem("Ignis Ruby") and Abyss.is_ignis_gem("Obsidian Shard") and not Abyss.is_ignis_gem("Sunlit Reef Pearl"))

local volcano = Abyss.volcano()
check("volcano is open ocean", volcano.x == 1650 and volcano.z == -1500)
check("volcano summit clears the caldera", volcano.summit > volcano.calderaY)
check("authored structures are present", #Abyss.structures() >= 8, tostring(#Abyss.structures()))

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("abyss spec: %d failed", failures))
end
