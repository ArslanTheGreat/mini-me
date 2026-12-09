--!strict
-- Pure persistence policy and state cleaning, shared by the server and the headless tests.
-- The store is injected (get/set functions), so the no-overwrite rule can be exercised with
-- a fake store outside Roblox.

local Abyss = require("./Abyss")
local Atlas = require("./Atlas")
local Cards = require("./Cards")
local Discoveries = require("./Discoveries")
local Mining = require("./Mining")
local Muses = require("./Muses")
local SaveRules = require("./SaveRules")
local Wayfarers = require("./Wayfarers")

local Persistence = {}

export type Values = {
	-- Version 4 adds the player's chosen Muse and the per-Muse bond album.
	-- Older saves load with the strongest owned gem as the default Muse.
	schemaVersion: number,
	gems: number,
	pickaxe: number,
	discovered: { [string]: boolean },
	-- Field notes read, NPCs met and mythicals witnessed. Filtered against the authored
	-- catalogue so a tampered save cannot invent a discovery id.
	codex: { [string]: boolean },
	-- npc id -> "active" | "done". Progress is derived from codex, never stored.
	quests: { [string]: string },
	-- Repeatable echo wisps collected. This has no ceiling and drives the endless loop.
	echoes: number,
	-- Territories the player has actually stood in. This is a travel log, not an unlock:
	-- access is always derived from the pickaxe level, which never goes down.
	visited: { [string]: boolean },
	equipped: string?,
	cardLevels: { [string]: number },
	fusion: { [string]: number },
	deck: { string },
	-- The character the player chose to bond with, independent of combat loadout.
	muse: string?,
	-- gem id -> earned bond points. Filtered to discovered gems and the authored ceiling.
	museBond: { [string]: number },
	-- v58 Abyssal Forge: owned dive gear and the marine/Ignis codex. The codex is
	-- cosmetic/content completion; it never mints a second currency.
	diveGear: number,
	marine: { [string]: boolean },
	ignis: { [string]: boolean },
	dirty: boolean,
	loadSucceeded: boolean,
}

export type Store = {
	get: (key: string) -> any,
	set: (key: string, value: any) -> (),
}

export type SaveResult = "saved" | "failed" | "skipped"

function Persistence.defaults(): Values
	return {
		schemaVersion = 5,
		gems = 0,
		pickaxe = 1,
		discovered = {},
		codex = {},
		quests = {},
		echoes = 0,
		-- Every player starts in the quarry, so the atlas already has its first stamp.
		visited = { quarry = true },
		equipped = nil,
		cardLevels = {},
		fusion = {},
		deck = {},
		muse = nil,
		museBond = {},
		diveGear = 0,
		marine = {},
		ignis = {},
		dirty = false,
		-- Never save a state whose real save could not be read: that would overwrite it.
		loadSucceeded = false,
	}
end

local function clean(raw: any, values: Values): Values
	if type(raw) ~= "table" then
		return values
	end
	local data = raw :: { [string]: any }

	local gems = data.gems
	if type(gems) == "number" and gems > 0 then
		values.gems = math.floor(gems)
	end

	local pickaxe = data.pickaxe
	if type(pickaxe) == "number" then
		values.pickaxe = math.clamp(math.floor(pickaxe), 1, 50)
	end

	local discovered = data.discovered
	if type(discovered) == "table" then
		for id, found in pairs(discovered) do
			if type(id) == "string" and found == true and Mining.by_id(id) then
				values.discovered[id] = true
			end
		end
	end

	local codex = data.codex
	if type(codex) == "table" then
		for id, found in pairs(codex) do
			if type(id) == "string" and found == true and Discoveries.by_id(id) then
				values.codex[id] = true
			end
		end
	end

	local quests = data.quests
	if type(quests) == "table" then
		for id, status in pairs(quests) do
			if type(id) == "string" and Wayfarers.by_id(id) and (status == "active" or status == "done") then
				values.quests[id] = status
			end
		end
	end

	local echoes = data.echoes
	if type(echoes) == "number" and echoes >= 0 then
		values.echoes = math.floor(echoes)
	end

	local visited = data.visited
	if type(visited) == "table" then
		for id, seen in pairs(visited) do
			if type(id) == "string" and seen == true and Atlas.is_id(id) then
				values.visited[id] = true
			end
		end
	end

	local equipped = data.equipped
	if type(equipped) == "string" and values.discovered[equipped] and Mining.by_id(equipped) then
		values.equipped = equipped
	end
	Persistence.equip_best(values)

	-- Card fields are deliberately filtered against the discovered roster. A tampered or
	-- old save may carry a card id/level the player did not earn; it is dropped, not trusted.
	local levels = data.cardLevels
	if type(levels) == "table" then
		for id, level in pairs(levels) do
			if type(id) == "string" and values.discovered[id] and Cards.by_id(id) and type(level) == "number" then
				values.cardLevels[id] = math.clamp(math.floor(level), 1, Cards.max_level())
			end
		end
	end
	local fusions = data.fusion
	if type(fusions) == "table" then
		for id, rank in pairs(fusions) do
			if type(id) == "string" and values.discovered[id] and Cards.by_id(id) and type(rank) == "number" then
				values.fusion[id] = math.clamp(math.floor(rank), 0, Cards.max_fusion())
			end
		end
	end
	local deck = data.deck
	local hadDeckField = type(deck) == "table"
	if hadDeckField then
		for _, id in deck do
			if type(id) == "string" and values.discovered[id] and Cards.by_id(id) then
				table.insert(values.deck, id)
			end
		end
	end
	-- Muse data is cleaned after discoveries, so a save cannot bond with an unowned gem.
	local muse = data.muse
	if type(muse) == "string" and values.discovered[muse] and Mining.by_id(muse) then
		values.muse = muse
	end
	-- Version 3 saves predate the field; let the strongest owned gem welcome them instead
	-- of dropping them into the gallery with nobody selected.
	if not values.muse then
		values.muse = values.equipped
	end
	local museBond = data.museBond
	if type(museBond) == "table" then
		for id, points in pairs(museBond) do
			if type(id) == "string" and values.discovered[id] and Mining.by_id(id)
				and type(points) == "number" and points > 0 then
				values.museBond[id] = math.clamp(math.floor(points), 0, Muses.max_points())
			end
		end
	end

	local gear = data.diveGear
	if type(gear) == "number" then
		values.diveGear = math.clamp(math.floor(gear), 0, 3)
	end
	local marine = data.marine
	if type(marine) == "table" then
		for name, found in pairs(marine) do
			if type(name) == "string" and found == true and Abyss.is_marine_gem(name) then
				values.marine[name] = true
			end
		end
	end
	local ignis = data.ignis
	if type(ignis) == "table" then
		for name, found in pairs(ignis) do
			if type(name) == "string" and found == true and Abyss.is_ignis_gem(name) then
				values.ignis[name] = true
			end
		end
	end

	local owned = Cards.owned_from_discovered(values.discovered, values.cardLevels, values.fusion)
	local deckOk = Cards.validate_deck(values.deck, owned)
	-- An explicit empty deck is a real choice (the UI's "Party cleared" state). Only an
	-- older save that predates the deck field gets the automatic starter party; otherwise a
	-- cleared party would silently refill on the next load.
	if not deckOk or (not hadDeckField and #values.deck == 0) then
		values.deck = Cards.auto_deck(values.discovered)
	end

	return values
end

-- The one auto-equip policy: the strongest discovered gem wins.
function Persistence.equip_best(values: Values)
	for id in values.discovered do
		local gem = Mining.by_id(id)
		local current = values.equipped and Mining.by_id(values.equipped) or nil
		if gem and Mining.stronger(gem, current) then
			values.equipped = gem.id
		end
	end
end

-- Record a real arrival. Returns true only for the first visit, so the caller can decide
-- whether to announce it and whether the state now needs saving.
-- Choose a Muse. This is a cosmetic/relationship choice, not a combat loadout: it is
-- validated against real discoveries but never changes mining power.
function Persistence.set_muse(values: Values, id: string): boolean
	if not values.discovered[id] or not Mining.by_id(id) then
		return false
	end
	if values.muse == id then
		return false
	end
	values.muse = id
	values.dirty = true
	return true
end

function Persistence.visit(values: Values, territoryId: string): boolean
	if not Atlas.is_id(territoryId) or values.visited[territoryId] then
		return false
	end
	values.visited[territoryId] = true
	values.dirty = true
	return true
end

-- Two reads, then give up. `waitFor` lets the server pause between attempts; tests pass nil.
function Persistence.load(key: string, store: Store, waitFor: ((number) -> ())?): Values
	local values = Persistence.defaults()
	local ok, result = false, nil
	for attempt = 1, 2 do
		ok, result = pcall(store.get, key)
		if ok then
			break
		end
		if attempt < 2 and waitFor then
			waitFor(1)
		end
	end
	if not ok then
		return values
	end
	values.loadSucceeded = true
	return clean(result, values)
end

function Persistence.snapshot(values: Values): { [string]: any }
	return {
		schemaVersion = values.schemaVersion,
		gems = values.gems,
		pickaxe = values.pickaxe,
		discovered = values.discovered,
		codex = values.codex,
		quests = values.quests,
		echoes = values.echoes,
		visited = values.visited,
		equipped = values.equipped,
		cardLevels = values.cardLevels,
		fusion = values.fusion,
		deck = values.deck,
		muse = values.muse,
		museBond = values.museBond,
		diveGear = values.diveGear,
		marine = values.marine,
		ignis = values.ignis,
	}
end

-- Returns why nothing was written ("skipped"), a failed write, or success. A failed read
-- always wins over a dirty state: the real save must not be replaced.
function Persistence.save(key: string, values: Values, store: Store): SaveResult
	if SaveRules.decide(values.dirty, values.loadSucceeded) ~= "save" then
		return "skipped"
	end
	local ok = pcall(store.set, key, Persistence.snapshot(values))
	if not ok then
		return "failed"
	end
	values.dirty = false
	return "saved"
end

return Persistence
