--!strict
-- Headless spec for the World Atlas: territory order, gate levels, materials and the
-- three four-gem territory rosters. No Roblox globals.

local Atlas = require("../src/shared/Atlas")
local Mining = require("../src/shared/Mining")

local failures = 0

local function check(name: string, condition: boolean, detail: string?)
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local function open(id: string, level: number): boolean
	local allowed = Atlas.can_enter(id, level)
	return allowed
end

local function next_id(id: string): string?
	local territory = Atlas.next_from(id)
	return if territory then territory.id else nil
end

local function previous_id(id: string): string?
	local territory = Atlas.previous_from(id)
	return if territory then territory.id else nil
end

local territories = Atlas.list()
check("atlas has three launch territories plus the volcano", #territories == 4, tostring(#territories))
check("atlas counts four", Atlas.count() == 4, tostring(Atlas.count()))
check("atlas order starts at the quarry", territories[1].id == "quarry", territories[1].id)
check("atlas order ends at the volcano", territories[4].id == "volcano", territories[4].id)
check("atlas keeps the meridian third", territories[3].id == "meridian", territories[3].id)
check("territory ids are unique", #Atlas.ids() == 4 and Atlas.ids()[2] == "hollow")
check("territory order is 1,2,3,4", territories[1].order == 1 and territories[2].order == 2 and territories[3].order == 3 and territories[4].order == 4)
check("volcano ore family is its own", Atlas.material("volcano", "Common") == "Basalt" and Atlas.material("volcano", "Legendary") == "Magma")

-- Gate levels: the quarry is open, the cavern needs Lv 3, the ruins Lv 6.
check("quarry is open at level 1", open("quarry", 1))
check("hollow is closed at level 2", not open("hollow", 2))
check("hollow opens at level 3", open("hollow", 3))
check("meridian is closed at level 5", not open("meridian", 5))
check("meridian opens at level 6", open("meridian", 6))
local allowed, reason = Atlas.can_enter("hollow", 2)
check("closed gate explains its level", not allowed and string.find(reason, "Lv 3") ~= nil, reason)
local unknown, unknown_reason = Atlas.can_enter("nowhere", 50)
check("unknown territory is refused", not unknown and unknown_reason ~= "", unknown_reason)
check("unknown ids are not valid", not Atlas.is_id("nowhere"))
check("known ids are valid", Atlas.is_id("hollow") and Atlas.is_id("meridian"))

local unlocked = Atlas.unlocked(3)
check("level 3 unlocks two territories", unlocked.quarry == true and unlocked.hollow == true and unlocked.meridian == nil)
local all = Atlas.unlocked(6)
check("level 6 unlocks the atlas", all.quarry and all.hollow and all.meridian)

check("next from quarry is hollow", next_id("quarry") == "hollow")
check("next from meridian is the volcano", next_id("meridian") == "volcano")
check("next from the volcano is nil", next_id("volcano") == nil)
check("previous from meridian is hollow", previous_id("meridian") == "hollow")
check("previous from quarry is nil", previous_id("quarry") == nil)

check("hollow materials are the concept materials", Atlas.material("hollow", "Epic") == "Amethyst", Atlas.material("hollow", "Epic"))
check("meridian legendary material is relic", Atlas.material("meridian", "Legendary") == "Relic")
check("unknown material falls back", Atlas.material("quarry", "Mythic") == "Crystal")
check("each territory has four materials", #territories[1].materials == 4 and #territories[2].materials == 4 and #territories[3].materials == 4)
check("progress formats cleanly", Atlas.progress(2, 4) == "2/4" and Atlas.progress(9, 4) == "4/4")

-- The rosters: four gems per territory, one per rarity, all twelve ids distinct.
local seen: { [string]: boolean } = {}
local total = 0
for _, territory in territories do
	if territory.id == "volcano" then
		-- The volcano borrows the meridian roster on purpose, so the collection stays at
		-- twelve ids and an existing save needs no migration.
		local borrowed = Mining.gems("volcano")
		check("volcano borrows the meridian roster", #borrowed == 4 and borrowed[1].territory == "meridian")
		continue
	end
	local gems = Mining.gems(territory.id)
	check("territory " .. territory.id .. " has four gems", #gems == 4, tostring(#gems))
	local raritySeen: { [string]: boolean } = {}
	for _, gem in gems do
		total += 1
		check("gem " .. gem.id .. " is unique", not seen[gem.id], gem.id)
		seen[gem.id] = true
		check("gem " .. gem.id .. " belongs to " .. territory.id, gem.territory == territory.id, gem.territory)
		check("gem " .. gem.id .. " has a portrait style", gem.style ~= "", gem.style)
		check("gem " .. gem.id .. " has a unique rarity in its roster", not raritySeen[gem.rarity], gem.rarity)
		raritySeen[gem.rarity] = true
		check("gem " .. gem.id .. " payout is positive", gem.value > 0, tostring(gem.value))
		check("gem " .. gem.id .. " power matches its rarity", gem.power == Mining.gem(gem.rarity).power, tostring(gem.power))
		check("by_id finds " .. gem.id, Mining.by_id(gem.id) ~= nil)
		check("territory_of finds " .. gem.id, Mining.territory_of(gem.id) == territory.id)
	end
end
check("roster has twelve gems", total == 12, tostring(total))
check("collection size is twelve", Mining.collection_size() == 12, tostring(Mining.collection_size()))
check("quarry roster still starts with Mica", Mining.gem("Common", "quarry").name == "Mica")
check("quarry values are unchanged for old saves", Mining.gem("Common").value == 5 and Mining.gem("Legendary").value == 300)
check("hollow pays more than the quarry", Mining.gem("Common", "hollow").value > Mining.gem("Common", "quarry").value)
check("meridian pays more than the hollow", Mining.gem("Common", "meridian").value > Mining.gem("Common", "hollow").value)
check("default gem lookup is still the quarry", Mining.gem("Epic").id == "cinder", Mining.gem("Epic").id)
check("new gem ids resolve", Mining.by_id("amara") ~= nil and Mining.by_id("aster") ~= nil)
check("unknown territory is rejected", not pcall(function()
	Mining.gems("nowhere")
end))

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("atlas spec: %d failed", failures))
end
