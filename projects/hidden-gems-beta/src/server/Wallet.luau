--!nonstrict
-- ServerScriptService/BetaServer/Wallet
-- One wallet per player, saved in the profile: Shards, EXP and Lumen.
-- Every other system adds and spends through here, so every move prints one line:
--   [Wallet] add shards +38 -> 38 src=cut Tier 2 core (I) player=Mundane_Lion
--   [Wallet] spend shards -50 -> 0 src=deepwell pull player=Mundane_Lion

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Logic = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("WalletLogic"))

local Wallet = {}
local started = false

local ATTR = { shards = "W_Shards", exp = "W_EXP", lumen = "W_Lumen" }

local function Save()
	return require(script.Parent:WaitForChild("Save"))
end

-- The profile is the owner. Wallet.ensure repairs a missing or broken table.
function Wallet.ensure(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return { shards = 0, exp = 0, lumen = 0 }
	end
	local p = Save().profile(player)
	local hadWallet = type(p.wallet) == "table"
	-- 2026-12-19: an old save may still carry Glimmer. Move it into EXP once, never error.
	if not hadWallet then
		local legacyG = p.glimmer
		if type(legacyG) == "number" and legacyG == legacyG and legacyG ~= math.huge and legacyG ~= -math.huge and legacyG > 0 then
			p.wallet = { shards = 0, exp = math.floor(legacyG), lumen = 0 }
		end
	elseif p.wallet.exp == nil then
		local old = p.wallet.glimmer
		if type(old) == "number" and old == old and old ~= math.huge and old ~= -math.huge and old > 0 then
			p.wallet.exp = math.floor(old)
		end
	end
	p.wallet = Logic.normalise(p.wallet)
	p.exp = math.max(tonumber(p.exp) or 0, p.wallet.exp or 0)
	-- Pass 3 round 14: only an old profile with no wallet table migrates a plain shard count. A real
	-- wallet that just spent down to 0 must stay at 0 instead of reading the old p.shards mirror back.
	if not hadWallet and (p.wallet.shards or 0) == 0 then
		local legacy = p.shards or p.dust or 0
		if type(legacy) == "number" and legacy > 0 then
			p.wallet.shards = math.floor(legacy)
		end
	end
	return p.wallet
end

function Wallet.balance(player, kind)
	if typeof(player) ~= "Instance" or type(kind) ~= "string" then
		return 0
	end
	return Logic.balance(Wallet.ensure(player), kind)
end

function Wallet.add(player, kind, amount, source)
	if typeof(player) ~= "Instance" or not player:IsA("Player") or type(kind) ~= "string" then
		return false, 0
	end
	local wallet = Wallet.ensure(player)
	local ok, balance = Logic.add(wallet, kind, amount)
	if ok and kind == "exp" then
		local p = Save().profile(player)
		local add = tonumber(amount) or 0
		if add == add and add > 0 then
			p.exp = (tonumber(p.exp) or 0) + math.floor(add)
		end
	end
	print(string.format("[Wallet] add %s +%s -> %d src=%s player=%s%s",
		tostring(kind), tostring(amount), balance, tostring(source or "?"), player.Name,
		if ok then "" else " (refused)"))
	Wallet.push(player)
	return ok, balance
end

function Wallet.spend(player, kind, amount, source)
	if typeof(player) ~= "Instance" or not player:IsA("Player") or type(kind) ~= "string" then
		return false, 0
	end
	local wallet = Wallet.ensure(player)
	local ok, balance = Logic.spend(wallet, kind, amount)
	print(string.format("[Wallet] spend %s -%s -> %d src=%s player=%s%s",
		tostring(kind), tostring(amount), balance, tostring(source or "?"), player.Name,
		if ok then "" else " (refused, not enough)"))
	Wallet.push(player)
	return ok, balance
end

-- Publishes the wallet to the client HUD and keeps the old fields in step. Save.push also carries
-- BETA_Cores and BETA_Pick for the bag, so one push keeps both read-only HUDs whole.
function Wallet.push(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return
	end
	local wallet = Wallet.ensure(player)
	local SaveMod = Save()
	local p = SaveMod.profile(player)
	p.shards = wallet.shards
	p.dust = wallet.shards
	if type(SaveMod.push) == "function" then
		SaveMod.push(player)
	end
	for _, kind in ipairs(Logic.KINDS) do
		player:SetAttribute(ATTR[kind], wallet[kind])
	end
	player:SetAttribute("BETA_Shards", wallet.shards)
	-- Pass 3 round 14: the Deep Well Shards chip reads DW_Shards. A cut or a shop spend goes through
	-- Wallet.add/spend, so publish the same balance there too instead of leaving the chip stale.
	player:SetAttribute("DW_Shards", wallet.shards)
end

-- Pass 3 round 9: push the saved wallet, core count and pick tier as soon as a player joins or
-- spawns, and for anyone already in the server when this starts. Nothing waits for a first add or spend.
function Wallet.start()
	if started then
		return
	end
	started = true
	local seen = setmetatable({}, { __mode = "k" })
	local function publish(player: Player)
		local ok, err = pcall(function()
			Wallet.push(player)
		end)
		if not ok then
			warn("[Wallet] initial push failed for " .. player.Name .. ": " .. tostring(err))
		end
	end
	local function watch(player: Player)
		if typeof(player) ~= "Instance" or not player:IsA("Player") then
			return
		end
		if seen[player] then
			return
		end
		seen[player] = true
		task.spawn(publish, player)
		player.CharacterAdded:Connect(function()
			task.spawn(publish, player)
		end)
	end
	Players.PlayerAdded:Connect(watch)
	Players.PlayerRemoving:Connect(function(player)
		seen[player] = nil
	end)
	for _, player in ipairs(Players:GetPlayers()) do
		watch(player)
	end
	print("[Wallet] initial wallet push ready")
end

function Wallet.summary(player)
	if typeof(player) ~= "Instance" then
		return "shards=0 exp=0 lumen=0"
	end
	local wallet = Wallet.ensure(player)
	return string.format("shards=%d exp=%d lumen=%d", wallet.shards, wallet.exp, wallet.lumen)
end

return Wallet
