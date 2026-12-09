--!strict
-- Pure tool progression. The server builds and validates the actual Roblox Tools; this
-- table owns unlock levels, reach and the tuning the headless specs can pin.
--
-- The pickaxe ladder is intentionally separate from the tool catalogue: every player
-- keeps the one click-to-mine pickaxe, while the utility tools are alternate approaches
-- to the same seam (drill, scanner, charge, grapple, light).

export type Kind = "Pickaxe" | "Drill" | "Scanner" | "Charge" | "Grapple" | "Lantern" | "Flare"

export type ToolSpec = {
	id: string,
	name: string,
	kind: Kind,
	unlockLevel: number,
	mineSpeed: number,
	areaOfEffect: number,
	description: string,
}

export type PickaxeTier = {
	id: string,
	name: string,
	level: number,
	damage: number,
	color: { number },
	core: { number },
}

local PICKAXE_TIERS: { PickaxeTier } = {
	{ id = "stone", name = "Stone", level = 1, damage = 1.0, color = { 158, 170, 178 }, core = { 242, 179, 92 } },
	{ id = "steel", name = "Hardened Steel", level = 3, damage = 1.35, color = { 170, 190, 205 }, core = { 141, 231, 255 } },
	{ id = "titanium", name = "Titanium", level = 6, damage = 1.8, color = { 188, 214, 230 }, core = { 80, 226, 245 } },
	{ id = "obsidian", name = "Obsidian", level = 9, damage = 2.4, color = { 110, 92, 168 }, core = { 183, 140, 255 } },
	{ id = "void", name = "Void-Forged", level = 12, damage = 3.2, color = { 80, 226, 245 }, core = { 168, 255, 249 } },
}

local TOOLS: { ToolSpec } = {
	{
		id = "drill",
		name = "Seismic Drill",
		kind = "Drill",
		unlockLevel = 4,
		mineSpeed = 2.6,
		areaOfEffect = 0,
		description = "Hold to bore; heat builds while the bit is under load.",
	},
	{
		id = "scanner",
		name = "Resonance Scanner",
		kind = "Scanner",
		unlockLevel = 3,
		mineSpeed = 0,
		areaOfEffect = 58,
		description = "Pings rare veins through stone and paints their outline.",
	},
	{
		id = "charge",
		name = "Blasting Charge",
		kind = "Charge",
		unlockLevel = 5,
		mineSpeed = 0,
		areaOfEffect = 13,
		description = "A timed charge that cracks every vein in its radius.",
	},
	{
		id = "grapple",
		name = "Spelunker's Grapple",
		kind = "Grapple",
		unlockLevel = 6,
		mineSpeed = 0,
		areaOfEffect = 78,
		description = "Pulls you toward a marked anchor across a shaft.",
	},
	{
		id = "lantern",
		name = "Candela Lantern",
		kind = "Lantern",
		unlockLevel = 2,
		mineSpeed = 0,
		areaOfEffect = 30,
		description = "A broad warm light for the descent; never runs dry.",
	},
	{
		id = "flare",
		name = "Flare Launcher",
		kind = "Flare",
		unlockLevel = 4,
		mineSpeed = 0,
		areaOfEffect = 24,
		description = "Lobs a burning marker into a dark gallery.",
	},
}

local TOOL_BY_ID: { [string]: ToolSpec } = {}
for _, spec in TOOLS do
	TOOL_BY_ID[spec.id] = spec
end

local ToolCatalog = {}

function ToolCatalog.tools(): { ToolSpec }
	return TOOLS
end

function ToolCatalog.by_id(id: string): ToolSpec?
	return TOOL_BY_ID[id]
end

function ToolCatalog.require(id: string): ToolSpec
	return assert(TOOL_BY_ID[id], string.format("unknown tool %q", id))
end

function ToolCatalog.pickaxe_tiers(): { PickaxeTier }
	return PICKAXE_TIERS
end

-- The highest tier at or below the player's pickaxe level.
function ToolCatalog.pickaxe_tier(level: number): PickaxeTier
	local value = math.max(1, math.floor(level))
	local picked = PICKAXE_TIERS[1]
	for _, tier in PICKAXE_TIERS do
		if value >= tier.level then
			picked = tier
		end
	end
	return picked
end

-- Fallback silhouette dressing shared by all five tiers. The bands are flatter than the
-- head collar and sit around the grip point, so the wooden shaft still shows between them.
function ToolCatalog.pickaxe_grip_bands(): { number }
	return { -0.70, -0.35, 0.00 }
end

-- The neon core is a small seam-side gem. The Void-Forged tier keeps a larger floating core.
function ToolCatalog.pickaxe_core_size(tierId: string): number
	if tierId == "void" then
		return 0.6
	end
	return 0.3
end

function ToolCatalog.next_pickaxe_tier(level: number): PickaxeTier?
	local value = math.max(1, math.floor(level))
	for _, tier in PICKAXE_TIERS do
		if tier.level > value then
			return tier
		end
	end
	return nil
end

-- Tools granted by the current pickaxe level. The pickaxe is handled separately.
function ToolCatalog.unlocked(level: number): { ToolSpec }
	local value = math.max(1, math.floor(level))
	local list: { ToolSpec } = {}
	for _, spec in TOOLS do
		if value >= spec.unlockLevel then
			table.insert(list, spec)
		end
	end
	return list
end

function ToolCatalog.is_unlocked(id: string, level: number): boolean
	local spec = ToolCatalog.by_id(id)
	return spec ~= nil and level >= spec.unlockLevel
end

function ToolCatalog.deep_requirement(): number
	return 8
end

function ToolCatalog.can_enter_deep(level: number): (boolean, string)
	local requirement = ToolCatalog.deep_requirement()
	if level >= requirement then
		return true, ""
	end
	return false, string.format("The Cinder Descent opens at pickaxe Lv %d", requirement)
end

-- Drill tuning. The server ticks at this interval, adds heat, and stops at the cap.
-- Server-side use gates. The client can fire a Tool.Activated more often than a human
-- can click; these cooldowns cap the world work one player can request per tool.
local COOLDOWNS: { [string]: number } = {
	drill = 0.5,
	scanner = 2.0,
	charge = 2.5,
	grapple = 2.0,
	lantern = 0,
	flare = 3.0,
}

function ToolCatalog.cooldown(id: string): number
	return COOLDOWNS[id] or 1
end

function ToolCatalog.drill_interval(): number
	return 0.24
end

function ToolCatalog.drill_heat_cap(): number
	return 100
end

function ToolCatalog.drill_heat_per_tick(): number
	return 7
end

function ToolCatalog.drill_cool_per_tick(): number
	return 13
end

function ToolCatalog.scanner_min_rarity(): string
	return "Epic"
end

function ToolCatalog.charge_fuse(): number
	return 2.0
end

function ToolCatalog.grapple_boost(): number
	return 74
end

function ToolCatalog.rarity_value(rarity: string): number
	if rarity == "Legendary" then
		return 4
	elseif rarity == "Epic" then
		return 3
	elseif rarity == "Rare" then
		return 2
	end
	return 1
end

return ToolCatalog
