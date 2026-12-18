--!strict
-- Shared/WalletLogic
-- Pure wallet math: no Roblox globals, so it can be tested on its own.
-- A wallet is one table with three counters. No counter may go below zero.

local WalletLogic = {}

WalletLogic.KINDS = { "shards", "glimmer", "lumen" }

WalletLogic.NAMES = { shards = "Shards", glimmer = "Glimmer", lumen = "Lumen" }

function WalletLogic.blank(): { [string]: number }
	return { shards = 0, glimmer = 0, lumen = 0 }
end

-- Any table in, a valid wallet out: unknown keys dropped, negatives and fractions cleaned.
function WalletLogic.normalise(value: any): { [string]: number }
	local out = WalletLogic.blank()
	if type(value) == "table" then
		for _, kind in ipairs(WalletLogic.KINDS) do
			local n = value[kind]
			if type(n) == "number" and n == n and n ~= math.huge and n > 0 then
				out[kind] = math.floor(n)
			end
		end
	end
	return out
end

function WalletLogic.balance(wallet: { [string]: number }, kind: string): number
	if type(wallet) ~= "table" or type(kind) ~= "string" then
		return 0
	end
	if wallet[kind] == nil then
		return 0
	end
	local raw = wallet[kind]
	if type(raw) ~= "number" or raw ~= raw or raw == math.huge or raw == -math.huge then
		return 0
	end
	if raw < 0 then
		return 0
	end
	return raw
end

-- Add a whole, positive amount. Returns ok and the new balance.
function WalletLogic.add(wallet: { [string]: number }, kind: string, amount: number): (boolean, number)
	if type(wallet) ~= "table" or type(kind) ~= "string" then
		return false, 0
	end
	if wallet[kind] == nil then
		return false, 0
	end
	if type(amount) ~= "number" or amount ~= amount or amount == math.huge or amount == -math.huge or amount <= 0 then
		local stored = wallet[kind]
		if type(stored) ~= "number" or stored ~= stored or stored == math.huge or stored == -math.huge or stored < 0 then
			stored = 0
		end
		return false, math.floor(stored)
	end
	local current = wallet[kind]
	if type(current) ~= "number" or current ~= current or current == math.huge or current == -math.huge or current < 0 then
		current = 0
	end
	wallet[kind] = math.floor(current) + math.floor(amount)
	return true, wallet[kind]
end

-- Spend a whole, positive amount. Refuses rather than going negative.
function WalletLogic.spend(wallet: { [string]: number }, kind: string, amount: number): (boolean, number)
	if type(wallet) ~= "table" or type(kind) ~= "string" then
		return false, 0
	end
	if wallet[kind] == nil then
		return false, 0
	end
	if type(amount) ~= "number" or amount ~= amount or amount == math.huge or amount == -math.huge or amount <= 0 then
		local stored = wallet[kind]
		if type(stored) ~= "number" or stored ~= stored or stored == math.huge or stored == -math.huge or stored < 0 then
			stored = 0
		end
		return false, math.floor(stored)
	end
	local current = wallet[kind]
	if type(current) ~= "number" or current ~= current or current == math.huge or current == -math.huge or current < 0 then
		return false, 0
	end
	local cost = math.floor(amount)
	if cost <= 0 then
		return false, current
	end
	if current < cost then
		return false, current
	end
	wallet[kind] = current - cost
	return true, wallet[kind]
end

-- Save round trip: what goes into the profile and comes back must be the same numbers.
function WalletLogic.roundTrip(wallet: { [string]: number }): { [string]: number }
	if type(wallet) ~= "table" then
		return WalletLogic.blank()
	end
	local stored = {}
	for _, kind in ipairs(WalletLogic.KINDS) do
		stored[kind] = wallet[kind] or 0
	end
	return WalletLogic.normalise(stored)
end

-- What the HUD shows: only the currencies the player has held.
function WalletLogic.held(wallet: { [string]: number }): { { kind: string, name: string, amount: number } }
	local out = {}
	if type(wallet) ~= "table" then
		return out
	end
	for _, kind in ipairs(WalletLogic.KINDS) do
		local raw = wallet[kind]
		if type(raw) == "number" and raw == raw and raw ~= math.huge and raw ~= -math.huge and raw > 0 then
			local amount = math.floor(raw)
			if amount > 0 then
				table.insert(out, { kind = kind, name = WalletLogic.NAMES[kind], amount = amount })
			end
		end
	end
	return out
end

return WalletLogic
