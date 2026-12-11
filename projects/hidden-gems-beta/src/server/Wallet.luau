--!nonstrict
-- ServerScriptService/BetaServer/Wallet
-- One wallet per player, saved in the profile: Shards, Glimmer and Lumen.
-- Every other system adds and spends through here, so every move prints one line:
--   [Wallet] add shards +38 -> 38 src=cut Tier 2 core (I) player=Mundane_Lion
--   [Wallet] spend shards -50 -> 0 src=deepwell pull player=Mundane_Lion

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Logic = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("WalletLogic"))

local Wallet = {}

local ATTR = { shards = "W_Shards", glimmer = "W_Glimmer", lumen = "W_Lumen" }

local function Save()
	return require(script.Parent:WaitForChild("Save"))
end

-- The profile is the owner. Wallet.ensure repairs a missing or broken table.
function Wallet.ensure(player)
	local p = Save().profile(player)
	p.wallet = Logic.normalise(p.wallet)
	-- old saves: a plain shard count becomes the shard wallet
	if (p.wallet.shards or 0) == 0 then
		local legacy = p.shards or p.dust or 0
		if type(legacy) == "number" and legacy > 0 then
			p.wallet.shards = math.floor(legacy)
		end
	end
	return p.wallet
end

function Wallet.balance(player, kind)
	return Logic.balance(Wallet.ensure(player), kind)
end

function Wallet.add(player, kind, amount, source)
	local wallet = Wallet.ensure(player)
	local ok, balance = Logic.add(wallet, kind, amount)
	print(string.format("[Wallet] add %s +%s -> %d src=%s player=%s%s",
		tostring(kind), tostring(amount), balance, tostring(source or "?"), player.Name,
		if ok then "" else " (refused)"))
	Wallet.push(player)
	return ok, balance
end

function Wallet.spend(player, kind, amount, source)
	local wallet = Wallet.ensure(player)
	local ok, balance = Logic.spend(wallet, kind, amount)
	print(string.format("[Wallet] spend %s -%s -> %d src=%s player=%s%s",
		tostring(kind), tostring(amount), balance, tostring(source or "?"), player.Name,
		if ok then "" else " (refused, not enough)"))
	Wallet.push(player)
	return ok, balance
end

-- Publishes the wallet to the client HUD and keeps the old fields in step.
function Wallet.push(player)
	local wallet = Wallet.ensure(player)
	for _, kind in ipairs(Logic.KINDS) do
		player:SetAttribute(ATTR[kind], wallet[kind])
	end
	local p = Save().profile(player)
	p.shards = wallet.shards
	p.dust = wallet.shards
	player:SetAttribute("BETA_Shards", wallet.shards)
end

function Wallet.summary(player)
	local wallet = Wallet.ensure(player)
	return string.format("shards=%d glimmer=%d lumen=%d", wallet.shards, wallet.glimmer, wallet.lumen)
end

return Wallet
