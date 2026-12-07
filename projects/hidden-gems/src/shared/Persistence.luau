--!strict
-- Pure persistence policy and state cleaning, shared by the server and the headless tests.
-- The store is injected (get/set functions), so the no-overwrite rule can be exercised with
-- a fake store outside Roblox.

local Mining = require("./Mining")
local SaveRules = require("./SaveRules")

local Persistence = {}

export type Values = {
	gems: number,
	pickaxe: number,
	discovered: { [string]: boolean },
	equipped: string?,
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
		gems = 0,
		pickaxe = 1,
		discovered = {},
		equipped = nil,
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

	local equipped = data.equipped
	if type(equipped) == "string" and values.discovered[equipped] and Mining.by_id(equipped) then
		values.equipped = equipped
	end
	Persistence.equip_best(values)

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
		gems = values.gems,
		pickaxe = values.pickaxe,
		discovered = values.discovered,
		equipped = values.equipped,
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
