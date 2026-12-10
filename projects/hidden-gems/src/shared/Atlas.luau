--!strict
-- The World Atlas: the three launch territories and the rules that connect them.
-- Pure Luau with no Roblox globals so the headless specs can pin the progression.
--
-- The concept order is Verdant Reach -> Hollow Lanterns -> Lost Meridian. A territory
-- opens when the pickaxe reaches its level, so the gate always shows a goal the player
-- can reach by mining, never a hidden currency. The quarry is the arrival zone.

export type Territory = {
	id: string,
	order: number,
	name: string,
	subtitle: string,
	-- Example materials from the concept guide, in rarity order. The server labels a
	-- vein with the matching material so each territory reads as its own place.
	materials: { string },
	-- Pickaxe level needed to walk through the gate.
	level: number,
	blurb: string,
	landmark: string,
	accent: { number },
}

local TERRITORIES: { Territory } = {
	{
		id = "quarry",
		order = 1,
		name = "Verdant Reach",
		subtitle = "Amberdeep quarry",
		materials = { "Quartz", "Jasper", "Copper", "Iron" },
		level = 1,
		blurb = "A bright canyon camp above the first crystal seam.",
		landmark = "The quarry gate arch",
		accent = { 122, 220, 190 },
	},
	{
		id = "hollow",
		order = 2,
		name = "Hollow Lanterns",
		subtitle = "Bioluminescent cavern",
		materials = { "Calcite", "Fluorite", "Amethyst", "Silver" },
		level = 3,
		blurb = "A glowing cavern of still water, stone arches and hanging crystal.",
		landmark = "The hanging lantern cluster",
		accent = { 158, 132, 255 },
	},
	{
		id = "meridian",
		order = 3,
		name = "Lost Meridian",
		subtitle = "Ancient ruins / deep shaft",
		materials = { "Garnet", "Jade", "Gold", "Relic" },
		level = 6,
		blurb = "A ruined gate, a bridge over the shaft and a sealed monumental door.",
		landmark = "The monumental sealed door",
		accent = { 238, 196, 112 },
	},
	{
		-- A boat or swim crossing, not a gate: the level is the tier the ore family is
		-- tuned for, not a lock on the beach.
		id = "volcano",
		order = 4,
		name = "Ember Isle",
		subtitle = "Volcanic caldera",
		materials = { "Basalt", "Obsidian", "Sulphur", "Magma" },
		level = 8,
		blurb = "Black rock, ash fall and a caldera that glows after dark.",
		landmark = "The caldera rim",
		accent = { 255, 126, 72 },
	},
}

local Atlas = {}

function Atlas.list(): { Territory }
	return TERRITORIES
end

function Atlas.count(): number
	return #TERRITORIES
end

function Atlas.by_id(id: string?): Territory?
	if not id then
		return nil
	end
	for _, territory in TERRITORIES do
		if territory.id == id then
			return territory
		end
	end
	return nil
end

function Atlas.require(id: string?): Territory
	return assert(Atlas.by_id(id), string.format("unknown territory %q", tostring(id)))
end

function Atlas.first(): Territory
	return TERRITORIES[1]
end

function Atlas.next_from(id: string): Territory?
	local territory = Atlas.by_id(id)
	if not territory then
		return nil
	end
	return TERRITORIES[territory.order + 1]
end

function Atlas.previous_from(id: string): Territory?
	local territory = Atlas.by_id(id)
	if not territory then
		return nil
	end
	local index = territory.order - 1
	if index < 1 then
		return nil
	end
	return TERRITORIES[index]
end

function Atlas.required_level(id: string): number
	return Atlas.require(id).level
end

function Atlas.can_enter(id: string, pickaxeLevel: number): (boolean, string)
	local territory = Atlas.by_id(id)
	if not territory then
		return false, "That expedition is not charted yet"
	end
	if pickaxeLevel >= territory.level then
		return true, ""
	end
	return false, string.format("%s opens at pickaxe Lv %d", territory.name, territory.level)
end

-- The level requirement is monotonic, so the unlock set is a pure function of progress.
-- Saved visits are a separate record: they remember where a player has been, not access.
function Atlas.unlocked(pickaxeLevel: number): { [string]: boolean }
	local unlocked: { [string]: boolean } = {}
	for _, territory in TERRITORIES do
		if pickaxeLevel >= territory.level then
			unlocked[territory.id] = true
		end
	end
	return unlocked
end

-- --- material labels -------------------------------------------------------
local RARITY_ORDER = { "Common", "Rare", "Epic", "Legendary" }

function Atlas.material(id: string, rarity: string): string
	local territory = Atlas.by_id(id)
	if not territory then
		return "Crystal"
	end
	for index, name in RARITY_ORDER do
		if name == rarity then
			return territory.materials[index]
		end
	end
	return "Crystal"
end

-- --- ids ------------------------------------------------------------------
function Atlas.ids(): { string }
	local ids: { string } = {}
	for _, territory in TERRITORIES do
		table.insert(ids, territory.id)
	end
	return ids
end

function Atlas.is_id(id: string?): boolean
	return Atlas.by_id(id) ~= nil
end

-- The atlas panel needs a short, stable progress line per territory.
function Atlas.progress(found: number, total: number): string
	if total <= 0 then
		return "0/0"
	end
	return string.format("%d/%d", math.clamp(found, 0, total), total)
end

return Atlas
