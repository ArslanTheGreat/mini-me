--!strict
-- Pure Hidden Gems card system: the twelve living gems become inspectable cards with
-- levels, fusion ranks, elemental affinities, passive abilities and a three-card party.
--
-- No Roblox globals. The server validates every deck/upgrade change; this module owns
-- the numbers so the headless specs can pin the economy without a DataStore or GUI.

local Mining = require("./Mining")

export type Rarity = "Common" | "Rare" | "Epic" | "Legendary" | "Transcendent"
export type Element = "Verdant" | "Prismatic" | "Volcanic" | "Cryo" | "Abyssal"

export type Attributes = {
	miningPower: number,
	dropMultiplier: number,
	staminaSpeedBonus: number,
	luckBonus: number,
}

export type Ability = {
	id: string,
	name: string,
	description: string,
	cooldown: number,
	isPassive: boolean,
}

export type Template = {
	id: string,
	name: string,
	rarity: Rarity,
	element: Element,
	attributes: Attributes,
	passive: Ability,
	active: Ability?,
	blurb: string,
	color: { number },
}

export type OwnedCard = {
	-- Stable per-owned-card handle. The roster has one instance per living gem, so the
	-- handle is deterministic; the field is still carried separately because the PDF's
	-- inventory/deck schema is instance-based, not template-based.
	instanceId: string,
	id: string,
	level: number,
	fusion: number,
}

export type Owned = { [string]: OwnedCard }

export type Bonus = {
	attributes: Attributes,
	leader: string?,
	active: Ability?,
	passives: { Ability },
	contribution: { [string]: number },
}

local MAX_LEVEL = 100
local MAX_FUSION = 5
local MAX_DECK = 3
local RARITY_ORDER: { [Rarity]: number } = { Common = 1, Rare = 2, Epic = 3, Legendary = 4, Transcendent = 5 }
-- A level-100 card should be an endgame investment, not an economy explosion. The
-- curve is linear and bounded: 3.5x at level 100 before fusion.
local LEVEL_SCALE = 0.025
local FUSION_SCALE = 0.08

local function base_attributes(rarity: Rarity): Attributes
	if rarity == "Common" then
		return { miningPower = 1.05, dropMultiplier = 1.02, staminaSpeedBonus = 1.02, luckBonus = 1.01 }
	elseif rarity == "Rare" then
		return { miningPower = 1.10, dropMultiplier = 1.05, staminaSpeedBonus = 1.03, luckBonus = 1.03 }
	elseif rarity == "Epic" then
		return { miningPower = 1.18, dropMultiplier = 1.10, staminaSpeedBonus = 1.05, luckBonus = 1.06 }
	elseif rarity == "Legendary" then
		return { miningPower = 1.30, dropMultiplier = 1.18, staminaSpeedBonus = 1.08, luckBonus = 1.12 }
	end
	-- Fusion rank 5 promotes a card's displayed tier to Transcendent; the base table is
	-- kept here so a future Transcendent template has a real stat line too.
	return { miningPower = 1.45, dropMultiplier = 1.28, staminaSpeedBonus = 1.12, luckBonus = 1.20 }
end

local function passive(id: string, name: string, description: string): Ability
	return {
		id = id,
		name = name,
		description = description,
		cooldown = 0,
		isPassive = true,
	}
end

local function active(id: string, name: string, description: string, cooldown: number): Ability
	return {
		id = id,
		name = name,
		description = description,
		cooldown = cooldown,
		isPassive = false,
	}
end

local function make(
	id: string,
	element: Element,
	passiveAbility: Ability,
	activeAbility: Ability?
): Template
	local gem = assert(Mining.by_id(id), "unknown gem " .. id)
	return {
		id = gem.id,
		name = gem.name,
		rarity = gem.rarity,
		element = element,
		attributes = base_attributes(gem.rarity),
		passive = passiveAbility,
		active = activeAbility,
		blurb = gem.blurb,
		color = gem.color,
	}
end

local TEMPLATES: { [string]: Template } = {
	mica = make(
		"mica",
		"Verdant",
		passive("mica.seam", "Steady Seam", "+6% mining power while Mica leads the deck."),
		active("mica.burst", "True Strike", "A 1.6x mining-power window for 8s. 18s cooldown.", 18)
	),
	sable = make(
		"sable",
		"Prismatic",
		passive("sable.dark", "Dark Reading", "+8% rare-vein luck while Sable is in the party."),
		nil
	),
	cinder = make(
		"cinder",
		"Volcanic",
		passive("cinder.heat", "Hot Pick", "+3% mining power from a hot pick while Cinder is in the party."),
		active("cinder.flare", "Cinder Flare", "A 1.35x mining-power burst for 6s. 24s cooldown.", 24)
	),
	halcyon = make(
		"halcyon",
		"Prismatic",
		passive("halcyon.halo", "Halcyon Halo", "+18% gem value and a soft gold trail."),
		active("halcyon.dawn", "Golden Hour", "Briefly doubles luck for the whole party.", 40)
	),
	lumen = make(
		"lumen",
		"Cryo",
		passive("lumen.lamp", "Calcite Lamp", "+3% rare-vein luck from a cool calcite glow."),
		nil
	),
	vesper = make(
		"vesper",
		"Abyssal",
		passive("vesper.veil", "Fluorite Veil", "+5% walk speed on long descents."),
		nil
	),
	amara = make(
		"amara",
		"Prismatic",
		passive("amara.bloom", "Amethyst Bloom", "+5% gem yield from prismatic bloom shards."),
		active("amara.bloomburst", "Bloom Burst", "A 1.5x gem-yield window for 8s. 28s cooldown.", 28)
	),
	selene = make(
		"selene",
		"Cryo",
		passive("selene.pool", "Still Pool", "A calm aura improves party luck by 10%."),
		nil
	),
	petra = make(
		"petra",
		"Volcanic",
		passive("petra.helm", "Ruin Helm", "Cave hazards deal less damage while Petra leads."),
		nil
	),
	juno = make(
		"juno",
		"Verdant",
		passive("juno.chisel", "Jade Chisel", "+4% gem yield from clean chisel cuts."),
		active("juno.mark", "Survey Mark", "A 1.5x rare-vein luck window for 12s. 20s cooldown.", 20)
	),
	auric = make(
		"auric",
		"Volcanic",
		passive("auric.sun", "Sun Shaft", "Gold seams pay a 12% bonus when Auric is equipped."),
		nil
	),
	aster = make(
		"aster",
		"Abyssal",
		passive("aster.prism", "Relic Prism", "+5% rare-vein luck from the sealed prism."),
		active("aster.open", "Prism Gate", "A 1.4x power and 1.5x luck window for 10s. 45s cooldown.", 45)
	),
}

local Cards = {}

function Cards.catalog(): { Template }
	local list: { Template } = {}
	for _, id in Mining.territories() do
		for _, gem in Mining.gems(id) do
			local template = TEMPLATES[gem.id]
			if template then
				table.insert(list, template)
			end
		end
	end
	return list
end

function Cards.by_id(id: string): Template?
	return TEMPLATES[id]
end

function Cards.require(id: string): Template
	return assert(TEMPLATES[id], string.format("unknown card %q", id))
end

function Cards.max_level(): number
	return MAX_LEVEL
end

function Cards.max_fusion(): number
	return MAX_FUSION
end

function Cards.max_deck(): number
	return MAX_DECK
end

function Cards.default_owned(id: string): OwnedCard
	assert(Cards.by_id(id), "unknown card " .. id)
	return { instanceId = id .. ":01", id = id, level = 1, fusion = 0 }
end

-- Stats grow with both level and fusion. The multiplier is bounded so a maxed card is
-- strong without making the first three veins irrelevant.
function Cards.stats(template: Template, level: number, fusion: number): Attributes
	local levelValue = math.clamp(math.floor(level), 1, MAX_LEVEL)
	local fusionValue = math.clamp(math.floor(fusion), 0, MAX_FUSION)
	local scale = 1 + (levelValue - 1) * LEVEL_SCALE + fusionValue * FUSION_SCALE
	local base = base_attributes(template.rarity)
	return {
		miningPower = base.miningPower * scale,
		dropMultiplier = base.dropMultiplier * scale,
		staminaSpeedBonus = base.staminaSpeedBonus * scale,
		luckBonus = base.luckBonus * scale,
	}
end

function Cards.stats_for(owned: OwnedCard): Attributes
	return Cards.stats(Cards.require(owned.id), owned.level, owned.fusion)
end

function Cards.upgrade_cost(level: number): number
	local value = math.clamp(math.floor(level), 1, MAX_LEVEL)
	return 30 * value * value
end

function Cards.fuse_cost(level: number, fusion: number): number
	local levelValue = math.clamp(math.floor(level), 1, MAX_LEVEL)
	local fusionValue = math.clamp(math.floor(fusion), 0, MAX_FUSION)
	return 120 * levelValue * (fusionValue + 1)
end

-- A deck is at most three distinct owned ids. Slot one is the leader (100% stats and
-- active ability); slots two and three are supports (50% stats and passive abilities).
function Cards.validate_deck(deck: { string }, owned: Owned): (boolean, string)
	if #deck > MAX_DECK then
		return false, string.format("a party can hold only %d cards", MAX_DECK)
	end
	local seen: { [string]: boolean } = {}
	for _, id in deck do
		if type(id) ~= "string" or not TEMPLATES[id] then
			return false, "unknown card in deck"
		end
		if seen[id] then
			return false, "the same card cannot fill two slots"
		end
		if not owned[id] then
			return false, "that card has not been discovered"
		end
		seen[id] = true
	end
	return true, ""
end

-- Deterministic starter deck: strongest discovered cards, one per id, leader first.
function Cards.auto_deck(discovered: { [string]: boolean }): { string }
	local candidates: { Template } = {}
	for id, found in discovered do
		local template = TEMPLATES[id]
		if found and template then
			table.insert(candidates, template)
		end
	end
	table.sort(candidates, function(a: Template, b: Template): boolean
		if RARITY_ORDER[a.rarity] ~= RARITY_ORDER[b.rarity] then
			return RARITY_ORDER[a.rarity] > RARITY_ORDER[b.rarity]
		end
		return a.id < b.id
	end)
	local deck: { string } = {}
	for _, template in candidates do
		if #deck >= MAX_DECK then
			break
		end
		table.insert(deck, template.id)
	end
	return deck
end

function Cards.owned_from_discovered(
	discovered: { [string]: boolean },
	levels: { [string]: number }?,
	fusions: { [string]: number }?
): Owned
	local owned: Owned = {}
	for id, found in discovered do
		if found and TEMPLATES[id] then
			owned[id] = {
				instanceId = id .. ":01",
				id = id,
				level = math.clamp(math.floor((levels and levels[id]) or 1), 1, MAX_LEVEL),
				fusion = math.clamp(math.floor((fusions and fusions[id]) or 0), 0, MAX_FUSION),
			}
		end
	end
	return owned
end

function Cards.deck_bonus(deck: { string }, owned: Owned): Bonus
	local valid = Cards.validate_deck(deck, owned)
	local bonus: Bonus = {
		attributes = { miningPower = 1, dropMultiplier = 1, staminaSpeedBonus = 1, luckBonus = 1 },
		leader = nil,
		active = nil,
		passives = {},
		contribution = {},
	}
	if not valid then
		return bonus
	end
	for index, id in deck do
		local card = owned[id]
		if card then
			local template = Cards.require(id)
			local weight = if index == 1 then 1 else 0.5
			local stats = Cards.stats_for(card)
			bonus.attributes.miningPower += (stats.miningPower - 1) * weight
			bonus.attributes.dropMultiplier += (stats.dropMultiplier - 1) * weight
			bonus.attributes.staminaSpeedBonus += (stats.staminaSpeedBonus - 1) * weight
			bonus.attributes.luckBonus += (stats.luckBonus - 1) * weight
			bonus.contribution[id] = weight
			table.insert(bonus.passives, template.passive)
			if index == 1 then
				bonus.leader = id
				bonus.active = template.active
			end
		end
	end
	-- Passives are not decoration: turn each equipped card's authored passive into a
	-- concrete modifier. The leader-only passives check slot one; every support passive
	-- uses the same 0.5 contribution as its stats, so a support is not secretly as strong
	-- as the leader. Petra's heat resistance lives in Boot.watch_heat because it needs the
	-- live character and the heat-zone geometry.
	for _, passiveAbility in bonus.passives do
		local key = passiveAbility.id
		local owner = string.match(key, "^([^%.]+)")
		local weight = if owner then (bonus.contribution[owner] or 0) else 1
		if key == "mica.seam" and bonus.leader == "mica" then
			bonus.attributes.miningPower += 0.06 * weight
		elseif key == "sable.dark" then
			bonus.attributes.luckBonus += 0.08 * weight
		elseif key == "cinder.heat" then
			bonus.attributes.miningPower += 0.03 * weight
		elseif key == "halcyon.halo" then
			bonus.attributes.dropMultiplier += 0.18 * weight
		elseif key == "lumen.lamp" then
			bonus.attributes.luckBonus += 0.03 * weight
		elseif key == "vesper.veil" then
			bonus.attributes.staminaSpeedBonus += 0.05 * weight
		elseif key == "amara.bloom" then
			bonus.attributes.dropMultiplier += 0.05 * weight
		elseif key == "selene.pool" then
			bonus.attributes.luckBonus += 0.10 * weight
		elseif key == "juno.chisel" then
			bonus.attributes.dropMultiplier += 0.04 * weight
		elseif key == "auric.sun" then
			bonus.attributes.dropMultiplier += 0.12 * weight
		elseif key == "aster.prism" then
			bonus.attributes.luckBonus += 0.05 * weight
		end
	end
	return bonus
end

-- The active slot is the leader's burst. A profile is data-only so the server and the
-- card UI share the same duration and multipliers without duplicating a table.
export type ActiveProfile = {
	duration: number,
	power: number,
	dropMultiplier: number,
	luckBonus: number,
	label: string,
}

function Cards.active_profile(ability: Ability?): ActiveProfile?
	if not ability or ability.isPassive then
		return nil
	end
	if ability.id == "mica.burst" then
		return { duration = 8, power = 1.6, dropMultiplier = 1, luckBonus = 1, label = "True Strike" }
	elseif ability.id == "cinder.flare" then
		return { duration = 6, power = 1.35, dropMultiplier = 1, luckBonus = 1, label = "Cinder Flare" }
	elseif ability.id == "halcyon.dawn" then
		return { duration = 10, power = 1, dropMultiplier = 1, luckBonus = 2, label = "Golden Hour" }
	elseif ability.id == "amara.bloomburst" then
		return { duration = 8, power = 1, dropMultiplier = 1.5, luckBonus = 1, label = "Bloom Burst" }
	elseif ability.id == "juno.mark" then
		return { duration = 12, power = 1, dropMultiplier = 1, luckBonus = 1.5, label = "Survey Mark" }
	elseif ability.id == "aster.open" then
		return { duration = 10, power = 1.4, dropMultiplier = 1, luckBonus = 1.5, label = "Prism Gate" }
	end
	return nil
end

-- Fusion 5 is the PDF's Transcendent presentation tier for a maxed living gem. The
-- template's own rarity still drives base stats; this is a display/promotion label.
function Cards.display_rarity(rarity: Rarity, fusion: number): Rarity
	if math.floor(fusion) >= MAX_FUSION then
		return "Transcendent"
	end
	return rarity
end

function Cards.can_upgrade(owned: OwnedCard, gems: number): (boolean, string)
	local level = math.clamp(math.floor(owned.level), 1, MAX_LEVEL)
	if level >= MAX_LEVEL then
		return false, "This card is already at max level"
	end
	local cost = Cards.upgrade_cost(level)
	if gems < cost then
		return false, string.format("Need %d more gems to level %s", cost - gems, Cards.require(owned.id).name)
	end
	return true, ""
end

function Cards.can_fuse(owned: OwnedCard, gems: number): (boolean, string)
	local level = math.clamp(math.floor(owned.level), 1, MAX_LEVEL)
	local fusion = math.clamp(math.floor(owned.fusion), 0, MAX_FUSION)
	if level < 5 then
		return false, "Reach card level 5 before fusing"
	end
	if fusion >= MAX_FUSION then
		return false, "This card is already fully fused"
	end
	local cost = Cards.fuse_cost(level, fusion)
	if gems < cost then
		return false, string.format("Need %d more gems to fuse %s", cost - gems, Cards.require(owned.id).name)
	end
	return true, ""
end

function Cards.fusion_label(fusion: number): string
	local value = math.clamp(math.floor(fusion), 0, MAX_FUSION)
	return string.rep("★", value) .. string.rep("☆", MAX_FUSION - value)
end

function Cards.rarity_order(rarity: Rarity): number
	return RARITY_ORDER[rarity] or 0
end

return Cards
