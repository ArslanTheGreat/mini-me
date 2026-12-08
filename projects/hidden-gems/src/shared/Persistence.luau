--!strict
-- Pure persistence policy and state cleaning, shared by the server and the headless tests.
-- The store is injected (get/set functions), so the no-overwrite rule can be exercised with
-- a fake store outside Roblox.

local Atlas = require("./Atlas")
local Cards = require("./Cards")
local Mining = require("./Mining")
local SaveRules = require("./SaveRules")

local Persistence = {}

export type Values = {
	-- Version 2 adds cards/decks. Older saves load as level-1 cards without losing gems.
	schemaVersion: number,
	gems: number,
	pickaxe: number,
	discovered: { [string]: boolean },
	-- Territories the player has actually stood in. This is a travel log, not an unlock:
	-- access is always derived from the pickaxe level, which never goes down.
	visited: { [string]: boolean },
	equipped: string?,
	cardLevels: { [string]: number },
	fusion: { [string]: number },
	deck: { string },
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
		schemaVersion = 2,
		gems = 0,
		pickaxe = 1,
		discovered = {},
		-- Every player starts in the quarry, so the atlas already has its first stamp.
		visited = { quarry = true },
		equipped = nil,
		cardLevels = {},
		fusion = {},
		deck = {},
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
		visited = values.visited,
		equipped = values.equipped,
		cardLevels = values.cardLevels,
		fusion = values.fusion,
		deck = values.deck,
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
