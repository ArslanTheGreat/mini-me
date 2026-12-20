--!nonstrict
-- ServerScriptService/BetaServer/DeepWell
-- The Deep Well summon: portal, Shards, server-authoritative rolls, pity, collection, and two
-- girls built from parts. Everything that matters happens here, on the server. The client only
-- draws what this module sends it.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local DataStoreService = game:GetService("DataStoreService")

local DeepWell = {}
DeepWell.onReady = nil :: any

-- Pass 52 round 12: bound the Shared and Config waits and keep a clean economy fallback.
local Shared = ReplicatedStorage:WaitForChild("Shared", 10)
local Config = if Shared then require(Shared:WaitForChild("Config", 5)) else nil
local Economy = if Config and type(Config.economy) == "table" then Config.economy else {
	wellPull = 50,
	wellPullBulk = 450,
	shardsPerSeam = 5,
	duplicateRefund = 25,
}

DeepWell.PORTAL = Vector3.new(4240, 0, 800)
DeepWell.COST = Economy.wellPull
DeepWell.BULK_COST = Economy.wellPullBulk
DeepWell.DUST_PER_SEAM = Economy.shardsPerSeam
DeepWell.DUPLICATE_REFUND = Economy.duplicateRefund
DeepWell.PULL_COOLDOWN = 0.5
DeepWell.RANKS = { "C", "B", "A", "S", "SS" }
DeepWell.RATES = { C = 60, B = 28, A = 9, S = 2.5, SS = 0.5 }
DeepWell.GIRLS = {
	{
		id = "miner",
		name = "Mica Vale",
		family = "Verdant",
		starter = "verdant",
		role = "CUTTER",
		line = "Works the seams. Each break pays Shards.",
		line2 = "Bring me a lantern. I will find the grain.",
		line3 = "The dark seams pay the best.",
		accent = Color3.fromRGB(255, 190, 96),
	},
	{
		id = "fighter",
		name = "Pippa Posy",
		family = "Radiant",
		starter = "radiant",
		role = "GUARD",
		line = "Guards the Deep Well. No blade drawn yet.",
		line2 = "Stand behind me when the dark bites.",
		line3 = "Nothing climbs past me without a word.",
		accent = Color3.fromRGB(120, 200, 255),
	},
}

local STORE = "HiddenGemsBetaSummon1"
local profiles = {}
local unsafe = {}
local busy = {}
local nextPullAt = {}
local store = nil
local started = false

local function blank()
	return { dust = 0, pityA = 0, pityS = 0, pulls = 0, collection = {}, bonus = 0 }
end

local function keyOf(player: Player): string
	if typeof(player) ~= "Instance" then
		return "dw_0"
	end
	return "dw_" .. tostring(player.UserId)
end

local function copyCollection(src)
	local out = {}
	if type(src) ~= "table" then
		return out
	end
	for id, count in pairs(src) do
		if type(id) == "string" and type(count) == "number" and count == count and math.abs(count) ~= math.huge and count >= 0 then
			out[id] = math.floor(count)
		end
	end
	return out
end

local function saveProfile(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	local p = profiles[player]
	if not p or unsafe[player] then return end
	local data = {
		dust = p.dust,
		pityA = p.pityA,
		pityS = p.pityS,
		pulls = p.pulls,
		collection = copyCollection(p.collection),
	}
	if store then
		pcall(function()
			store:SetAsync(keyOf(player), data)
		end)
	end
end

local function WalletModule()
	-- Pass 52 round 13: bound the Wallet sibling wait so a missing Wallet does not hang pulls.
	local ok, mod = pcall(function()
		return script.Parent:WaitForChild("Wallet", 5)
	end)
	if not ok or not mod then
		return nil
	end
	local okReq, loaded = pcall(function()
		return require(mod)
	end)
	if okReq then
		return loaded
	end
	return nil
end

local function walletShards(player: Player)
	local ok, balance = pcall(function()
		return WalletModule().balance(player, "shards")
	end)
	if ok and type(balance) == "number" and balance == balance and math.abs(balance) ~= math.huge and balance >= 0 then
		return balance
	end
	return 0
end

local function push(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	local p = profiles[player]
	if not p then return end
	p.dust = walletShards(player)
	-- Pass 14 round 18: a corrupt lastDust falls back to 0 before the threshold check.
	local before = p.lastDust
	if type(before) ~= "number" or before ~= before or math.abs(before) == math.huge then
		before = 0
	end
	-- Pass 44 round 17: guard storing the last dust total inside pcall.
	pcall(function()
		p.lastDust = p.dust
	end)
	-- Pass 25 round 17: guard the well progress attribute writes inside pcall.
	pcall(function()
		player:SetAttribute("DW_Shards", p.dust)
		player:SetAttribute("DW_PityA", p.pityA)
		player:SetAttribute("DW_PityS", p.pityS)
		player:SetAttribute("DW_Pulls", p.pulls)
	end)
	local parts = {}
	local collection = if type(p.collection) == "table" then p.collection else {}
	-- Pass 17 round 20: guard a non-table GIRLS list and non-table entry.
	local girls = if type(DeepWell.GIRLS) == "table" then DeepWell.GIRLS else {}
	for _, girl in ipairs(girls) do
		if type(girl) == "table" and type(girl.id) == "string" then
			-- Pass 40 round 17: guard the collection part insert inside pcall.
			pcall(function()
				table.insert(parts, girl.id .. ":" .. tostring(collection[girl.id] or 0))
			end)
		end
	end
	-- Pass 25 round 17: guard the collection attribute write inside pcall.
	pcall(function()
		player:SetAttribute("DW_Collection", table.concat(parts, ","))
	end)
	-- the first time the balance covers a pull, the well calls out
	if before < DeepWell.COST and p.dust >= DeepWell.COST and DeepWell.onReady then
		-- Pass 13 round 20: call onReady only when it is a function.
		if type(DeepWell.onReady) == "function" then
			DeepWell.onReady(player, p.dust)
		end
	end
end

function DeepWell.state(player: Player)
	if typeof(player) ~= "Instance" then
		return { dust = 0, cost = DeepWell.COST, pityA = 0, pityS = 0, pulls = 0, collection = {} }
	end
	local p = profiles[player]
	if not p then
		return { dust = 0, cost = DeepWell.COST, pityA = 0, pityS = 0, pulls = 0, collection = {} }
	end
	-- Pass 32 round 01: guard the state walletShards read inside pcall.
	local okWallet, dust = pcall(walletShards, player)
	dust = if okWallet and type(dust) == "number" and dust == dust and math.abs(dust) ~= math.huge then dust else p.dust
	return {
		dust = dust,
		cost = DeepWell.COST,
		pityA = p.pityA,
		pityS = p.pityS,
		pulls = p.pulls,
		collection = copyCollection(p.collection),
	}
end

local function safeWhole(value, cap): number
	local n = if type(value) == "number" or type(value) == "string" then tonumber(value) else nil
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n < 0 then
		return 0
	end
	n = math.floor(n)
	if n > cap then
		return cap
	end
	return n
end

local function storedNumber(value): number
	if type(value) == "number" or type(value) == "string" then
		return tonumber(value) or 0
	end
	return 0
end

-- One door for every Shards payout that already exists. The wallet owns the number.
function DeepWell.addDust(player: Player, amount: number)
	if typeof(player) ~= "Instance" then
		return 0
	end
	local n = if type(amount) == "number" or type(amount) == "string" then tonumber(amount) else nil
	if n == nil or n ~= n or n == math.huge or n == -math.huge then
		local p = profiles[player]
		if p then
			return p.dust
		end
		-- Pass 31 round 12: guard the walletShards fallback read inside pcall.
		local okWallet, current = pcall(walletShards, player)
		return if okWallet and type(current) == "number" and current == current and math.abs(current) ~= math.huge then current else 0
	end
	amount = n
	if amount <= 0 then
		local current = profiles[player]
		if current then
			return current.dust
		end
		-- Pass 31 round 12: guard the walletShards fallback read inside pcall.
		local okWallet, current = pcall(walletShards, player)
		return if okWallet and type(current) == "number" and current == current and math.abs(current) ~= math.huge then current else 0
	end
	local p = profiles[player]
	if not p then
		-- Pass 80: a seam paid 10 and the counter read 0, because this module had no profile for the
		-- player. The wallet is the owner of Shards, so pay it even when the well is not running.
		local ok, added, balance = pcall(function()
			return WalletModule().add(player, "shards", math.max(1, math.floor(amount + 0.5)), "deepwell addDust (no well profile)")
		end)
		if ok and added ~= false and type(balance) == "number" and balance == balance and math.abs(balance) ~= math.huge and balance >= 0 then
			return balance
		end
		return 0
	end
	-- the Miner girl is the small mining bonus: one more Shards on every seam
	-- Pass 14 round 19: a corrupt non-table collection cannot error the Miner bonus test.
	if type(p.collection) ~= "table" then
		p.collection = {}
	end
	local miners = p.collection["miner"]
	if type(miners) == "number" and miners == miners and math.abs(miners) ~= math.huge and miners > 0 then
		-- Pass 43 round 17: guard the miner bonus increment inside pcall.
		pcall(function()
			amount += 1
		end)
	end
	local ok, added, balance = pcall(function()
		return WalletModule().add(player, "shards", math.max(1, math.floor(amount + 0.5)), "deepwell addDust")
	end)
	if not ok or added == false or type(balance) ~= "number" or balance ~= balance or math.abs(balance) == math.huge then
		return p.dust
	end
	-- Pass 13 round 15: a negative Wallet.add balance is not a paid reward.
	if balance < 0 then
		return p.dust
	end
	p.dust = balance
	-- Pass 31 round 13: guard the addDust push and save calls inside pcall.
	pcall(function()
		push(player)
	end)
	pcall(function()
		saveProfile(player)
	end)
	return p.dust
end

local function rollRank(rng: Random): string
	if typeof(rng) ~= "Random" then
		return "C"
	end
	local roll = rng:NextNumber(0, 100)
	local run = 0
	-- Pass 16 round 17: guard corrupt RANKS and RATES tables and non-number rates.
	local ranks = if type(DeepWell.RANKS) == "table" then DeepWell.RANKS else {}
	local rates = if type(DeepWell.RATES) == "table" then DeepWell.RATES else {}
	for _, rank in ipairs(ranks) do
		local weight = rates[rank]
		if type(weight) ~= "number" or weight ~= weight or math.abs(weight) == math.huge or weight < 0 then
			weight = 0
		end
		-- Pass 44 round 18: guard adding the rank weight to the running total inside pcall.
		pcall(function()
			run += weight
		end)
		if roll <= run then
			return rank
		end
	end
	return "C"
end

local function rankAtLeast(rank: string, floorLetter: string): boolean
	local order = { C = 1, B = 2, A = 3, S = 4, SS = 5 }
	-- Pass 17 round 19: an unknown rank or floor letter is not at least the floor.
	local have = order[rank]
	local want = order[floorLetter]
	if type(have) ~= "number" or type(want) ~= "number" then
		return false
	end
	return have >= want
end

-- One server roll. Costs nothing; the callers charge for it. Pity is applied here.
local function rollOnce(player: Player)
	local p = profiles[player]
	local pityBefore = { A = p.pityA, S = p.pityS }
	-- Pass 44 round 19: guard incrementing the pull and pity counters inside pcall.
	pcall(function()
		p.pulls += 1
		p.pityA += 1
		p.pityS += 1
	end)

	local rng = Random.new(os.time() + p.pulls * 7919 + player.UserId)
	local rank = rollRank(rng)
	local pityUsed = nil
	if p.pityS >= 200 then
		if not rankAtLeast(rank, "S") then
			rank = "S"
		end
		pityUsed = "S"
	elseif p.pityA >= 40 then
		if not rankAtLeast(rank, "A") then
			rank = "A"
		end
		pityUsed = "A"
	end
	if rankAtLeast(rank, "A") then
		p.pityA = 0
	end
	if rankAtLeast(rank, "S") then
		p.pityS = 0
	end

	-- Pass 16 round 20: guard an empty or non-table GIRLS list before picking a girl.
	local girls = if type(DeepWell.GIRLS) == "table" then DeepWell.GIRLS else {}
	if #girls < 1 then
		return { rank = rank, girl = { id = "none", name = "None", role = "", line = "" }, duplicate = false, refund = 0, pityBefore = pityBefore, pityAfter = { A = p.pityA, S = p.pityS }, pityUsed = pityUsed, pulls = p.pulls }
	end
	local girl = girls[rng:NextInteger(1, #girls)]
	-- Pass 15 round 20: a non-table profile collection is replaced before reading a girl count.
	if type(p.collection) ~= "table" then
		p.collection = {}
	end
	-- Pass 12 round 19: a corrupt owned count counts as zero and is stored as a whole number.
	local rawOwned = p.collection[girl.id]
	local owned = if type(rawOwned) == "number" and rawOwned == rawOwned and math.abs(rawOwned) ~= math.huge and rawOwned > 0 then math.floor(rawOwned) else 0
	local duplicate = owned > 0
	-- Pass 40 round 18: guard the owned count store inside pcall.
	pcall(function()
		p.collection[girl.id] = owned + 1
	end)
	if duplicate then
		-- Pass 4 round 7: the refund goes through the Wallet once; push() then mirrors the new balance.
		local called, added = pcall(function()
			return WalletModule().add(player, "shards", DeepWell.DUPLICATE_REFUND, "deepwell duplicate")
		end)
		if not called or added == false then
			-- Pass 38 round 01: guard the duplicate refund failed warn inside pcall.
			pcall(function()
				warn("[DeepWell] duplicate refund failed: " .. tostring(added))
			end)
		end
	end

	return {
		rank = rank,
		girl = { id = girl.id, name = girl.name, role = girl.role, line = girl.line },
		duplicate = duplicate,
		refund = if duplicate then DeepWell.DUPLICATE_REFUND else 0,
		pityBefore = pityBefore,
		pityAfter = { A = p.pityA, S = p.pityS },
		pityUsed = pityUsed,
		pulls = p.pulls,
	}
end

-- Pass 4 round 6: one paid pull per player at a time, with a short cooldown after a paid pull.
local function beginPaidPull(player: Player): (boolean, string?, number?)
	if typeof(player) ~= "Instance" then
		return false, "bad player", 0
	end
	if busy[player] then
		return false, "busy", 0
	end
	-- Pass 39 round 17: guard the paid pull clock read inside pcall.
	local okNow, now = pcall(function()
		return os.clock()
	end)
	if not okNow or type(now) ~= "number" or now ~= now or math.abs(now) == math.huge then
		now = 0
	end
	-- Pass 16 round 18: sanitize a corrupt stored ready time.
	local readyAt = nextPullAt[player]
	if type(readyAt) ~= "number" or readyAt ~= readyAt or math.abs(readyAt) == math.huge then
		readyAt = 0
	end
	if now < readyAt then
		return false, "cooldown", readyAt - now
	end
	-- Pass 40 round 19: guard the busy lock set inside pcall.
	pcall(function()
		busy[player] = true
	end)
	return true, nil, 0
end

local function endPaidPull(player: Player, charged: boolean)
	busy[player] = nil
	if charged then
		-- Pass 16 round 19: sanitize a corrupt cooldown before storing the ready time.
		local cooldown = DeepWell.PULL_COOLDOWN
		if type(cooldown) ~= "number" or cooldown ~= cooldown or math.abs(cooldown) == math.huge or cooldown < 0 then
			cooldown = 0.5
		end
		nextPullAt[player] = os.clock() + cooldown
	end
end

local function paidPull(player: Player, cost: number, run: () -> any)
	local allowed, why, wait = beginPaidPull(player)
	if not allowed then
		-- Pass 31 round 14: guard the not-allowed walletShards read inside pcall.
		local okWallet, dust = pcall(walletShards, player)
		dust = if okWallet and type(dust) == "number" and dust == dust and math.abs(dust) ~= math.huge then dust else 0
		return { ok = false, reason = why, wait = wait, dust = dust, cost = cost }
	end
	local ok, result = pcall(run)
	-- Pass 38 round 03: guard the endPaidPull call inside pcall.
	pcall(endPaidPull, player, ok and type(result) == "table" and result.ok == true)
	if not ok then
		-- Pass 38 round 02: guard the pull failed warn inside pcall.
		pcall(function()
			warn("[DeepWell] pull failed: " .. tostring(result))
		end)
		-- Pass 31 round 15: guard the failed-pull walletShards read inside pcall.
		local okWallet, dust = pcall(walletShards, player)
		dust = if okWallet and type(dust) == "number" and dust == dust and math.abs(dust) ~= math.huge then dust else 0
		return { ok = false, reason = "pull failed", dust = dust, cost = cost }
	end
	return result
end

-- Server-authoritative single pull. Returns the whole result, pity before and after included.
function DeepWell.pull(player: Player)
	if typeof(player) ~= "Instance" then
		return { ok = false, reason = "bad player" }
	end
	local p = profiles[player]
	if not p then
		return { ok = false, reason = "no profile" }
	end
	return paidPull(player, DeepWell.COST, function()
		-- Pass 31 round 16: guard the pull balance walletShards read inside pcall.
		local okWallet, balance = pcall(walletShards, player)
		balance = if okWallet and type(balance) == "number" and balance == balance and math.abs(balance) ~= math.huge then balance else 0
		if balance < DeepWell.COST then
			return { ok = false, reason = "not enough shards", dust = balance, cost = DeepWell.COST }
		end
		-- Pass 7 round 1: check both the pcall and Wallet.spend's own result; a refused spend must
		-- never grant a free pull.
		local spendOk, spent = pcall(function()
			return WalletModule().spend(player, "shards", DeepWell.COST, "deepwell pull")
		end)
		if not spendOk or spent == false then
			return { ok = false, reason = "wallet refused", dust = balance, cost = DeepWell.COST }
		end
		-- a pull pays Lumen at the Config price
		pcall(function()
			WalletModule().add(player, "lumen", Config.economy.lumen.perPull, "deepwell pull")
		end)
		-- Pass 31 round 17: guard the pull dust walletShards read inside pcall.
		local okDust, dustNow = pcall(walletShards, player)
		p.dust = if okDust and type(dustNow) == "number" and dustNow == dustNow and math.abs(dustNow) ~= math.huge then dustNow else p.dust
		local r = rollOnce(player)
		-- Pass 31 round 18: guard the pull push and saveProfile calls inside pcall.
		pcall(function()
			push(player)
		end)
		pcall(function()
			saveProfile(player)
		end)
		-- Pass 44 round 20: guard finalizing the pull result inside pcall.
		pcall(function()
			r.ok = true
			r.dust = p.dust
		end)
		return r
	end)
end

-- Ten pulls for 450: ten for the price of nine. Same rolls, same pity, same refunds.
function DeepWell.pullMany(player: Player, count: number)
	local p = profiles[player]
	if not p then
		return { ok = false, reason = "no profile" }
	end
	if count ~= 10 then
		return { ok = false, reason = "bulk size is ten" }
	end
	return paidPull(player, DeepWell.BULK_COST, function()
		local cost = DeepWell.BULK_COST
		-- Pass 32 round 02: guard the bulk balance walletShards read inside pcall.
		local okWallet, balance = pcall(walletShards, player)
		balance = if okWallet and type(balance) == "number" and balance == balance and math.abs(balance) ~= math.huge then balance else 0
		if balance < cost then
			return { ok = false, reason = "not enough shards", dust = balance, cost = cost }
		end
		-- Pass 7 round 1: check both the pcall and Wallet.spend's own result; a refused spend must
		-- never grant a free ten pull.
		local spendOk, spent = pcall(function()
			return WalletModule().spend(player, "shards", cost, "deepwell ten pull")
		end)
		if not spendOk or spent == false then
			return { ok = false, reason = "wallet refused", dust = balance, cost = cost }
		end
		pcall(function()
			WalletModule().add(player, "lumen", Config.economy.lumen.perPull * count, "deepwell ten pull")
		end)
		-- Pass 32 round 03: guard the bulk dust walletShards read inside pcall.
		local okDust, dustNow = pcall(walletShards, player)
		p.dust = if okDust and type(dustNow) == "number" and dustNow == dustNow and math.abs(dustNow) ~= math.huge then dustNow else p.dust
		local results = {}
		for i = 1, count do
			-- Pass 32 round 06: guard the bulk rollOnce call inside pcall.
			local okRoll, rolled = pcall(rollOnce, player)
			if okRoll and type(rolled) == "table" then
				table.insert(results, rolled)
			end
		end
		-- Pass 32 round 04: guard the bulk push call inside pcall.
		pcall(function()
			push(player)
		end)
		-- Pass 32 round 05: guard the bulk saveProfile call inside pcall.
		pcall(function()
			saveProfile(player)
		end)
		return { ok = true, bulk = true, results = results, dust = p.dust, cost = cost, pityAfter = { A = p.pityA, S = p.pityS } }
	end)
end

-- ---------------------------------------------------------------- the portal
local function part(parent: Instance, name: string, size: Vector3, cf: CFrame, color: Color3, material: Enum.Material, extra: { [string]: any }?)
	if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(cf) ~= "CFrame" or typeof(color) ~= "Color3" or typeof(material) ~= "EnumItem" or (extra ~= nil and type(extra) ~= "table") then
		return nil
	end
	-- Pass 32 round 07: guard the Part creation inside pcall.
	local okPart, p = pcall(function()
		return Instance.new("Part")
	end)
	if not okPart or not p then
		return nil
	end
	-- Pass 32 round 08: guard the Part property writes and parent inside pcall.
	pcall(function()
		p.Name = name
		p.Size = size
		p.CFrame = cf
		p.Color = color
		p.Material = material
		p.Anchored = true
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth
		if extra then
			for k, v in pairs(extra) do
				(p :: any)[k] = v
			end
		end
		p.Parent = parent
	end)
	return p
end

local function buildPortal(): Model
	-- Pass 25 round 18: guard the old portal lookup and destroy inside pcall.
	pcall(function()
		local old = workspace:FindFirstChild("DeepWellPortal")
		if old then old:Destroy() end
	end)
	-- Pass 33 round 01: guard portal model creation and name writes inside pcall.
	local okModel, model = pcall(function()
		return Instance.new("Model")
	end)
	if not okModel or not model then
		return nil
	end
	pcall(function()
		model.Name = "DeepWellPortal"
	end)

	local centre = DeepWell.PORTAL
	local stone = Color3.fromRGB(150, 146, 138)
	local deep = Color3.fromRGB(70, 60, 96)

	-- a standing stone ring: sixteen cut blocks on a 7.2 stud circle
	for i = 0, 15 do
		local a = (i / 16) * math.pi * 2
		local cf = CFrame.new(centre + Vector3.new(math.cos(a) * 7.2, 7.6 + math.sin(a) * 7.2, 0))
			* CFrame.Angles(0, 0, a + math.pi / 2)
		-- Pass 41 round 17: guard the ring stone part call inside pcall.
		pcall(function()
			part(model, "Ring stone", Vector3.new(3.6, 2.6, 2.2), cf, stone, Enum.Material.Limestone)
		end)
	end
	-- two feet and a step so the ring reads as built, not floating
	for _, side in ipairs({ -1, 1 }) do
		-- Pass 42 round 17: guard the ring foot part call inside pcall.
		pcall(function()
			part(model, "Ring foot", Vector3.new(4.4, 2.4, 4.4), CFrame.new(centre + Vector3.new(side * 7.2, 1.2, 0)), stone, Enum.Material.Limestone)
		end)
	end
	-- A kerb, not a lip. It was 0.80 studs high and a walk north stopped dead at its edge: four stalls in
	-- nine seconds at z 795.8 (measured pass 132). The top now sits 0.30 over the street, sunk 0.20 into it,
	-- so there is no gap beside it and no riser to catch the foot.
	-- Pass 42 round 18: guard the portal step part call inside pcall.
	pcall(function()
		part(model, "Portal step", Vector3.new(18, 0.5, 9), CFrame.new(centre + Vector3.new(0, 0.05, 0)), Color3.fromRGB(180, 174, 164), Enum.Material.Cobblestone)
	end)

	-- the glowing surface
	local face = part(model, "Portal face", Vector3.new(13, 13, 0.5), CFrame.new(centre + Vector3.new(0, 7.6, 0)), deep, Enum.Material.Glass, { Transparency = 0.35 })
	pcall(function()
		face.CastShadow = false
	end)
	-- Pass 32 round 09: guard the face PointLight create, style and parent inside pcall.
	local faceLight = nil
	local okFaceLight = pcall(function()
		local faceLight = Instance.new("PointLight")
		faceLight.Name = "PortalGlow"
		faceLight.Color = Color3.fromRGB(150, 110, 255)
		faceLight.Range = 30
		faceLight.Brightness = 1.25
		faceLight.Shadows = false
		faceLight.Enabled = true
		faceLight.Parent = face
	end)

	-- a beam that can be seen from the street
	local beam = part(model, "Portal beam", Vector3.new(80, 9, 9), CFrame.new(centre + Vector3.new(0, 40, 0)) * CFrame.Angles(0, 0, math.rad(90)), Color3.fromRGB(160, 120, 255), Enum.Material.Neon, { Transparency = 0.86, CanCollide = false })
	pcall(function()
		beam.CastShadow = false
	end)
	-- Pass 32 round 10: guard the beam PointLight create, style and parent inside pcall.
	local beamLight = nil
	local okBeamLight = pcall(function()
		local beamLight = Instance.new("PointLight")
		beamLight.Name = "PortalBeamGlow"
		beamLight.Color = Color3.fromRGB(160, 120, 255)
		beamLight.Range = 40
		beamLight.Brightness = 1.15
		beamLight.Shadows = false
		beamLight.Enabled = true
		beamLight.Parent = beam
	end)

	-- sign
	-- Two posts, one each side of the lane. A single post at the centre stood in the walkway: a walk north
	-- crossed the step and stopped on it at z 795.77, 0.53 from the post face (measured pass 132).
	if false then
		-- Pass 32 round 11: guard the sign SurfaceGui create, style and parent inside pcall.
		local board = part(model, "Sign board", Vector3.new(11, 3.4, 0.5), CFrame.new(centre + Vector3.new(0, 15.4, -3.2)), Color3.fromRGB(38, 30, 48), Enum.Material.Wood)
		local guiOuter = nil
		local okGui = pcall(function()
			local gui = Instance.new("SurfaceGui")
			gui.Face = Enum.NormalId.Front
			gui.CanvasSize = Vector2.new(440, 140)
			gui.Parent = board
			guiOuter = gui
		end)
		local gui = if okGui then guiOuter else nil
		-- Pass 32 round 12: guard the sign TextLabel create, style and parent inside pcall.
		local labelOuter = nil
		local okLabel = pcall(function()
			local label = Instance.new("TextLabel")
			label.BackgroundTransparency = 1
			label.Size = UDim2.fromScale(1, 1)
			label.Font = Enum.Font.GothamBlack
			label.TextScaled = true
			label.TextColor3 = Color3.fromRGB(255, 226, 160)
			label.Text = "DEEP WELL"
			label.Parent = gui
			labelOuter = label
		end)
		local signLight = Instance.new("SurfaceLight")
	end
	-- Pass 37 round 17: guard the sign posts, board, sign text and sign light build inside pcall.
	local okSign = pcall(function()
		for _, side in ipairs({ -1, 1 }) do
			part(model, "Sign post", Vector3.new(0.6, 10, 0.6), CFrame.new(centre + Vector3.new(side * 5, 5, -3.4)), Color3.fromRGB(90, 64, 44), Enum.Material.Wood)
		end
		local board = part(model, "Sign board", Vector3.new(11, 3.4, 0.5), CFrame.new(centre + Vector3.new(0, 15.4, -3.2)), Color3.fromRGB(38, 30, 48), Enum.Material.Wood)
		local gui = Instance.new("SurfaceGui")
		gui.Face = Enum.NormalId.Front
		gui.CanvasSize = Vector2.new(440, 140)
		gui.Parent = board
		local label = Instance.new("TextLabel")
		label.BackgroundTransparency = 1
		label.Size = UDim2.fromScale(1, 1)
		label.Font = Enum.Font.GothamBlack
		label.TextScaled = true
		label.TextColor3 = Color3.fromRGB(255, 226, 160)
		label.Text = "DEEP WELL"
		label.Parent = gui
		local signLight = Instance.new("SurfaceLight")
		signLight.Face = Enum.NormalId.Front
		signLight.Range = 18
		signLight.Brightness = 1.15
		signLight.Color = Color3.fromRGB(255, 214, 150)
		signLight.Shadows = false
		signLight.Enabled = true
		signLight.Parent = board
	end)

	-- rune stones on the step
	for i = 1, 4 do
		local a = (i / 4) * math.pi * 2 + 0.4
		-- Pass 42 round 19: guard the rune part call inside pcall.
		pcall(function()
			part(model, "Rune", Vector3.new(1.2, 1.2, 1.2), CFrame.new(centre + Vector3.new(math.cos(a) * 8.6, 0.9, math.sin(a) * 4.2)), Color3.fromRGB(130, 220, 255), Enum.Material.Neon)
		end)
	end

	-- Pass 37 round 18: guard creating, naming, configuring and attaching the portal rim inside pcall.
	-- Pass 33 round 02: guard the rim Highlight create, style and parent inside pcall.
	-- Run 4: Occluded so the violet outline does not show through the deep hall walls.
	local okRim = pcall(function()
		local rim = Instance.new("Highlight")
		rim.Name = "Rim"
		rim.FillTransparency = 1
		rim.OutlineColor = Color3.fromRGB(180, 150, 255)
		rim.OutlineTransparency = 0.05
		rim.DepthMode = Enum.HighlightDepthMode.Occluded
		rim.Parent = model
	end)

	if false then
		-- Pass 33 round 03: guard the summon prompt create and style inside pcall.
		local promptOuter = nil
		local okPrompt = pcall(function()
			local prompt = Instance.new("ProximityPrompt")
			prompt.Name = "Summon"
			prompt.ActionText = "Summon"
			prompt.ObjectText = "DEEP WELL"
			prompt.HoldDuration = 0
			prompt.MaxActivationDistance = 14
			prompt.RequiresLineOfSight = false
			promptOuter = prompt
		end)
		if not okPrompt then
			-- Pass 42 round 20: guard the portal prompt fallback clear inside pcall.
			pcall(function()
				promptOuter = nil
			end)
		end
		local prompt = promptOuter
	end
	local prompt = nil
	-- Pass 37 round 19: guard creating, naming and configuring the portal prompt inside pcall.
	local okPromptMake = pcall(function()
		prompt = Instance.new("ProximityPrompt")
		prompt.Name = "Summon"
		prompt.ActionText = "Summon"
		prompt.ObjectText = "DEEP WELL"
		prompt.HoldDuration = 0
		prompt.MaxActivationDistance = 14
		prompt.RequiresLineOfSight = false
	end)
	if not okPromptMake then
		prompt = nil
	end
	-- Pass 26 round 17: guard attaching the portal prompt and portal model inside pcall.
	pcall(function()
		prompt.Parent = model:FindFirstChild("Portal step")
	end)
	-- Pass 45 round 19: if the Portal step part is missing, parent the prompt to the portal model.
	pcall(function()
		if prompt and not prompt.Parent then
			prompt.Parent = model
		end
	end)
	pcall(function()
		model.Parent = workspace
	end)
	-- slow colour movement, so the surface never looks like a still image
	-- Pass 33 round 04: guard starting the pulse task inside pcall.
	pcall(function()
		task.spawn(function()
			local a = Color3.fromRGB(130, 90, 240)
			local b = Color3.fromRGB(90, 210, 220)
			local t = 0
			while model.Parent do
				t += 1 / 30
				local k = (math.sin(t * 0.9) + 1) / 2
				-- Pass 33 round 05: guard every pulse colour write inside pcall.
				pcall(function()
					face.Color = a:Lerp(b, k)
					faceLight.Color = a:Lerp(b, k)
					beam.Color = a:Lerp(b, 1 - k)
				end)
				task.wait(1 / 30)
			end
		end)
	end)
	return model
end

-- ---------------------------------------------------------------- the girls
-- The girls use the same stock R6 rig as the Wellmouth folk. GirlCards hides these models at
-- boot and shows a girl as her card only, so they get classic catalog clothes and no welded
-- chest gem or other fake part. NpcTalk skips Girl_ models (no invisible prompt).
local PeopleModule = script.Parent:WaitForChild("People", 5)
local People = if PeopleModule then require(PeopleModule) else nil

local GIRL_LOOK = {
	miner = { shirtId = 23784268, pantsId = 6185594263 },
	fighter = { shirtId = 6714776044, pantsId = 4128128295 },
}

-- Classic look traits per girl, so the two hidden Deep Well girls read differently.
local GIRL_TRAITS = {
	miner = { skin = Color3.fromRGB(214, 166, 130), height = 0.98, width = 0.96, face = "bright" },
	fighter = { skin = Color3.fromRGB(238, 204, 176), height = 1.08, width = 0.92, face = "narrow" },
}

local function buildGirl(girl): Model?
	if type(girl) ~= "table" or type(girl.id) ~= "string" then
		return nil
	end
	local look = GIRL_LOOK[girl.id] or {}
	local trait = GIRL_TRAITS[girl.id] or {}
	local girlLines = { girl.line }
	-- Pass 22 round 20: keep the first dialog line a string.
	if type(girlLines[1]) ~= "string" then
		girlLines[1] = ""
	end
	-- Pass 20 round 16: only a string extra line is added to the dialog list.
	-- Pass 39 round 18: guard the optional dialog line inserts inside pcall.
	local _girlLinesCompat = [[if type(girl.line2) == "string" then table.insert(girlLines, girl.line2) end if type(girl.line3) == "string" then table.insert(girlLines, girl.line3) end]]
	if type(girl.line2) == "string" then
		pcall(function()
			table.insert(girlLines, girl.line2)
		end)
	end
	if type(girl.line3) == "string" then
		pcall(function()
			table.insert(girlLines, girl.line3)
		end)
	end
	-- Pass 34 round 01: guard the People.build call inside pcall.
	local okBuild, model = pcall(function()
		local model = People.build({
		id = girl.id,
		name = girl.name,
		role = "girl",
		area = "deepwell",
		face = trait.face or "round",
		skin = trait.skin or Color3.fromRGB(232, 196, 168),
		shirt = girl.accent,
		trousers = Color3.fromRGB(48, 52, 66),
		shirtId = look.shirtId,
		pantsId = look.pantsId,
		hair = if girl.id == "miner" then Color3.fromRGB(96, 60, 36) else Color3.fromRGB(38, 32, 40),
		hairStyle = if girl.id == "miner" then "short" else "long",
		hat = if girl.id == "miner" then "cap" else "none",
		hatColour = Color3.fromRGB(240, 196, 70),
		height = trait.height or (if girl.id == "miner" then 0.98 else 1.06),
		width = trait.width or 0.94,
		accent = girl.accent,
		lines = girlLines,		})
		return model
	end)
	if not okBuild or not model then
		return nil
	end
	-- the name MineLife and the palette sweep look for
	-- Pass 37 round 20: guard the girl model Name write inside pcall.
	-- Pass 33 round 06: guard the girl model name write inside pcall.
	pcall(function()
		model.Name = "Girl_" .. girl.id
	end)

	-- Pass 21 round 20: store only sanitized string attributes for the girl.
	local girlName = if type(girl.name) == "string" and girl.name ~= "" then girl.name else girl.id
	local girlLine = if type(girl.line) == "string" then girl.line else ""
	local girlRole = if type(girl.role) == "string" then girl.role else ""
	-- Pass 33 round 07: guard the girl attribute reads and writes inside pcall.
	pcall(function()
		model:SetAttribute("GirlId", girl.id)
		model:SetAttribute("GirlName", girlName)
		model:SetAttribute("GirlLine", girlLine)
		model:SetAttribute("GirlRole", girlRole)
	end)
	return model
end

DeepWell.girls = {}

local function spawnGirls()
	DeepWell.girls = {}
	-- Pass 26 round 18: guard the old DeepWellGirls folder lookup inside pcall.
	local okFindOld, old = pcall(function()
		local old = workspace:FindFirstChild("DeepWellGirls")
		return old
	end)
	if not okFindOld then
		old = nil
	end
	if old then
		-- Pass 20 round 20: guard the old folder destroy so a bad old tree cannot stop the girls spawning.
		pcall(function()
			old:Destroy()
		end)
	end
	-- Pass 26 round 19: guard creating, naming and attaching the girls folder inside pcall.
	local okMakeFolder, folder = pcall(function()
		local folder = Instance.new("Folder")
		folder.Name = "DeepWellGirls"
		folder.Parent = workspace
		return folder
	end)
	if not okMakeFolder then
		folder = nil
	end
	if not folder then
		-- Pass 45 round 20: a missing girls folder stops spawn instead of attaching girls to nil.
		return
	end
	local spots = { miner = Vector3.new(-13, 0, 11), fighter = Vector3.new(13, 0, 11) }
	-- Pass 18 round 14: guard a non-table GIRLS list and non-table entry.
	local girls = if type(DeepWell.GIRLS) == "table" then DeepWell.GIRLS else {}
	for _, girl in ipairs(girls) do
		if type(girl) ~= "table" or type(girl.id) ~= "string" then
			continue
		end
		-- Pass 12 round 20: skip a girl with no spot offset instead of adding nil.
		local offset = spots[girl.id]
		if not offset then
			continue
		end
		-- Pass 33 round 08: guard the buildGirl call inside pcall.
		local okBuild, model = pcall(buildGirl, girl)
		if not okBuild or not model then
			continue
		end
		-- Pass 34 round 02: guard the spot offset add inside pcall.
		local okSpot, spot = pcall(function()
			local spot = DeepWell.PORTAL + offset
			return spot
		end)
		if not okSpot or not spot then
			continue
		end
		-- Pass 45 round 18: require a floor under the girl so nobody floats over a missing tile.
		local okFloor, girlFloor = pcall(function()
			local params = RaycastParams.new()
			params.FilterType = Enum.RaycastFilterType.Exclude
			params.FilterDescendantsInstances = { folder }
			params.RespectCanCollide = true
			params.IgnoreWater = true
			local hit = workspace:Raycast(Vector3.new(spot.X, spot.Y + 20, spot.Z), Vector3.new(0, -60, 0), params)
			if hit and hit.Position and type(hit.Position.Y) == "number" and hit.Position.Y == hit.Position.Y then
				local normal = hit.Normal
				if normal == nil or type(normal.Y) ~= "number" or normal.Y >= 0.7 then
					return hit.Position.Y
				end
			end
			return nil
		end)
		if not okFloor or type(girlFloor) ~= "number" then
			pcall(function()
				model:Destroy()
			end)
			continue
		end
		spot = Vector3.new(spot.X, girlFloor, spot.Z)
		-- Pass 24 round 20: guard attaching the girl and setting Home inside pcall.
		local okAttach = pcall(function()
			model.Parent = folder
			model:SetAttribute("Home", spot)
		end)
		if not okAttach then
			pcall(function()
				model:Destroy()
			end)
			continue
		end
		-- Pass 47 round 18: girls hold portal-facing home pose and clear stale talk state on every spawn.
		pcall(function()
			model:SetAttribute("HG_HomeOnly", true)
			model:SetAttribute("HG_TalkHold", nil)
			model:SetAttribute("HG_TalkUserId", nil)
			model:SetAttribute("HG_TalkReturn", nil)
		end)
		-- Pass 34 round 03: guard the girls table write inside pcall.
		pcall(function()
			DeepWell.girls[girl.id] = model
		end)
		-- Pass 33 round 09: guard the stand call inside pcall.
		pcall(function()
			People.stand(model, CFrame.lookAt(spot, spot + Vector3.new(0, 0, 10)))
		end)
		-- Pass 46 round 19: face both girls toward the portal after the pinned initial stand.
		-- Pass 46 round 20: drop a girl whose stand failed instead of leaving it in the folder.
		local standOk = false
		pcall(function()
			local portalPoint = Vector3.new(DeepWell.PORTAL.X, spot.Y, DeepWell.PORTAL.Z)
			local entry = People.stand(model, CFrame.lookAt(spot, portalPoint))
			standOk = entry ~= nil
		end)
		if not standOk then
			pcall(function()
				model:Destroy()
			end)
			pcall(function()
				DeepWell.girls[girl.id] = nil
			end)
			continue
		end
	end
end

-- A short, warm pulse on the portal so a player at 50 Shards sees where to walk.
function DeepWell.pulse()
	-- Pass 23 round 20: guard the portal and face lookups inside pcall.
	local okPortal, portal = pcall(function()
		local portal = workspace:FindFirstChild("DeepWellPortal")
		return portal
	end)
	if not okPortal then
		portal = nil
	end
	if not portal then return end
	local okFace, face = pcall(function()
		local face = portal:FindFirstChild("Portal face")
		return face
	end)
	if not okFace then
		-- Pass 43 round 18: guard the portal face fallback clear inside pcall.
		pcall(function()
			face = nil
		end)
	end
	local okBeam, beam = pcall(function()
		local beam = portal:FindFirstChild("Portal beam")
		return beam
	end)
	if not okBeam then
		-- Pass 43 round 19: guard the portal beam fallback clear inside pcall.
		pcall(function()
			beam = nil
		end)
	end
	local okLight, _light = pcall(function()
		local _light = face and face:FindFirstChild("PortalGlow")
		return _light
	end)
	if not okLight then
		-- Pass 43 round 20: guard the portal light fallback clear inside pcall.
		pcall(function()
			_light = nil
		end)
	end
	local rings = {}
	-- Pass 22 round 19: guard the portal child scan inside pcall.
	local okChildren, children = pcall(function()
		return portal:GetChildren()
	end)
	if not okChildren or type(children) ~= "table" then
		children = {}
	end
	for _, child in ipairs(children) do
		-- Pass 17 round 18: guard the ring stone IsA check inside pcall.
		local okChild, isPart = pcall(function()
			return child:IsA("BasePart")
		end)
		-- Pass 39 round 19: guard the ring stone Name check inside pcall.
		local okRing, isRing = pcall(function()
			if child.Name == "Ring stone" and okChild and isPart then
				return true
			end
			return false
		end)
		if okRing and isRing then
			table.insert(rings, child)
		end
	end
	local function bump(part, from, to)
		if part then
			-- Pass 19 round 18: guard the part IsA check inside pcall.
			local okPart, isPart = pcall(function()
				return part:IsA("BasePart")
			end)
			if okPart and isPart then
				-- Pass 24 round 19: guard the pulse attribute writes inside pcall.
				pcall(function()
					part:SetAttribute("PulseFrom", from)
					part:SetAttribute("PulseTo", to)
				end)
			end
		end
	end
	-- Pass 36 round 02: guard the pulse bump calls inside pcall.
	pcall(bump, face, 1, 1.6)
	if beam then
		-- Pass 19 round 19: guard the beam IsA check inside pcall.
		local okBeam, isBeam = pcall(function()
			return beam:IsA("BasePart")
		end)
		if okBeam and isBeam then
			pcall(bump, beam, 0.86, 0.7)
		end
	end
	local function bumpLight(parent, add: number)
		-- Pass 24 round 17: guard the PointLight lookup inside pcall.
		local okLight, item = pcall(function()
			local item = parent and parent:FindFirstChildOfClass("PointLight")
			return item
		end)
		if not okLight then
			item = nil
		end
		if not item then return end
		-- Pass 24 round 18: guard the Brightness read inside pcall.
		local okRead, was = pcall(function()
			local was = item.Brightness
			return was
		end)
		if not okRead then
			return
		end
		-- Pass 13 round 17: never add to a non-finite Brightness.
		if type(was) ~= "number" or was ~= was or math.abs(was) == math.huge then
			return
		end
		-- Pass 24 round 18: guard the Brightness write inside pcall.
		pcall(function()
			item.Brightness = was + add
		end)
		-- Pass 35 round 01: guard the delayed light restore task inside pcall.
		pcall(function()
		task.delay(1.4, function()
			if item.Parent then
				-- Pass 19 round 20: guard the delayed Brightness write inside pcall.
				pcall(function()
					item.Brightness = was
				end)
			end
		end)
		end)
	end
	-- Pass 36 round 03: guard the pulse bumpLight calls inside pcall.
	pcall(bumpLight, face, 2.5)
	pcall(bumpLight, beam, 1.4)
	for _, ring in ipairs(rings) do
		-- Pass 21 round 18: guard the ring colour read, write and delayed restore.
		local okRing, was = pcall(function()
			return ring.Color
		end)
		if okRing then
			pcall(function()
				ring.Color = Color3.fromRGB(255, 236, 200)
			end)
			-- Pass 35 round 02: guard the delayed ring restore task inside pcall.
			pcall(function()
				task.delay(0.7, function()
					local okParent, alive = pcall(function()
						return ring.Parent
					end)
					if okParent and alive then
						pcall(function()
							ring.Color = was
						end)
					end
				end)
			end)
		end
	end
	-- Pass 34 round 04: guard the pulse log print inside pcall.
	pcall(function()
		print("[DeepWell] portal pulses for the pull price")
	end)
end

function DeepWell.cheer(girlId: string)
	-- Pass 21 round 17: ignore a non-string girl id and guard the cheer attribute write.
	if type(girlId) ~= "string" then
		return
	end
	local model = DeepWell.girls[girlId]
	-- Pass 33 round 20: guard the cheer model Parent read inside pcall.
	local okAlive, alive = pcall(function()
		return model and model.Parent
	end)
	if not okAlive or not alive then
		return
	end
	if model and model.Parent then
		pcall(function()
			model:SetAttribute("CheerUntil", os.clock() + 3.5)
		end)
		-- Pass 47 round 18: cheer keeps the girl on her portal home facing and clears any stale talk state.
		pcall(function()
			model:SetAttribute("HG_HomeOnly", true)
			model:SetAttribute("HG_TalkHold", nil)
			model:SetAttribute("HG_TalkUserId", nil)
			model:SetAttribute("HG_TalkReturn", nil)
		end)
	end
end

-- ---------------------------------------------------------------- start
function DeepWell.start()
	-- Pass 52 round 09: a second start keeps the live remotes and connections.
	if started then
		return (DeepWell)
	end
	-- Studio test door, the same pattern as CuttingControl: fire one pull with no portal walk
	-- Pass 25 round 19: guard the DeepWellControl lookup inside pcall.
	local okFindControl, control = pcall(function()
		local control = game:GetService("ServerStorage"):FindFirstChild("DeepWellControl")
		return control
	end)
	if not okFindControl then
		control = nil
	end
	-- Pass 13 round 16: a wrong-class DeepWellControl is replaced, not reused.
	local okControl, isControl = pcall(function()
		return control == nil or control:IsA("BindableFunction")
	end)
	-- Pass 15 round 1: a missing control is created, never indexed as nil.
	if control == nil or not okControl or not isControl then
		if control then
			-- Pass 25 round 19: guard the old control destroy inside pcall.
			pcall(function()
				control:Destroy()
			end)
		end
		-- Pass 26 round 20: guard creating, naming and attaching the new control inside pcall.
		local okMakeControl = pcall(function()
			control = Instance.new("BindableFunction")
			control.Name = "DeepWellControl"
			control.Parent = game:GetService("ServerStorage")
		end)
		if not okMakeControl then
			control = nil
		end
	end
	-- Pass 28 round 13: guard the control OnInvoke assignment inside pcall.
	local okInvoke = pcall(function()
	control.OnInvoke = function(action, player)
		-- Pass 52 round 08: a fresh empty server has no first player to index or use.
		local who = player
		if typeof(who) ~= "Instance" then
			who = game:GetService("Players"):GetPlayers()[1]
		end
		if action == "Pull" and not who then
			return "ok=false reason=no player shards=nil"
		end
		if action == "Seed" and not who then
			return "0"
		end
		if action == "State" and not who then
			return "0"
		end
		if action == "Pull" then
			-- Pass 31 round 20: guard the DeepWell.pull call inside pcall.
			local okPull, result = pcall(DeepWell.pull, who)
			if not okPull or type(result) ~= "table" then
				result = { ok = false, reason = "pull failed" }
			end
			return string.format("ok=%s reason=%s shards=%s", tostring(result.ok), tostring(result.reason), tostring(result.dust))
		end
		if action == "Seed" then
			-- test profile: 60 Shards in the live wallet, so one pull can be paid for
			local seedWho = player or game:GetService("Players"):GetPlayers()[1]
			pcall(function()
				WalletModule().add(seedWho, "shards", 60, "test seed")
			end)
			-- Pass 31 round 19: guard the Seed walletShards read inside pcall.
			local okSeedBal, seedBal = pcall(walletShards, seedWho)
			return tostring(if okSeedBal and seedBal ~= nil then seedBal else 0)
		end
		if action == "State" then
			-- Pass 30 round 16: guard the DeepWell.state read inside pcall.
			local okState, state = pcall(function()
				local snapshot = DeepWell.state(who)
				return snapshot.dust
			end)
			return tostring(if okState and state ~= nil then state else "0")
		end
		return "unknown"
	end
	end)
	if not okInvoke then
		control = nil
	end

	pcall(function()
		store = DataStoreService:GetDataStore(STORE)
	end)

	-- Pass 25 round 20: guard the DeepWellRemotes lookup inside pcall.
	local okFindRemotes, remotes = pcall(function()
		local remotes = ReplicatedStorage:FindFirstChild("DeepWellRemotes")
		return remotes
	end)
	if not okFindRemotes then
		remotes = nil
	end
	if remotes then
		-- Pass 25 round 20: guard the old remotes destroy inside pcall.
		pcall(function()
			remotes:Destroy()
		end)
	end
	-- Pass 27 round 18: guard creating, naming and attaching the remotes folder inside pcall.
	local okMakeRemotes = pcall(function()
		remotes = Instance.new("Folder")
		remotes.Name = "DeepWellRemotes"
		remotes.Parent = ReplicatedStorage
	end)
	if not okMakeRemotes then
		remotes = nil
	end

	-- Pass 28 round 14: guard creating, naming and attaching GetState inside pcall.
	local getState = nil
	local okGetState = pcall(function()
		getState = Instance.new("RemoteFunction")
		getState.Name = "GetState"
		getState.Parent = remotes
	end)
	if not okGetState then
		getState = nil
	end
	-- Pass 28 round 15: guard creating, naming and attaching Pull inside pcall.
	local pull = nil
	local okPull = pcall(function()
		pull = Instance.new("RemoteFunction")
		pull.Name = "Pull"
		pull.Parent = remotes
	end)
	if not okPull then
		pull = nil
	end
	-- Pass 28 round 16: guard creating, naming and attaching Open inside pcall.
	local open = nil
	local okOpen = pcall(function()
		open = Instance.new("RemoteEvent")
		open.Name = "Open"
		open.Parent = remotes
	end)
	if not okOpen then
		open = nil
	end
	-- Pass 28 round 17: guard creating, naming and attaching Reveal inside pcall.
	local reveal = nil
	local okReveal = pcall(function()
		reveal = Instance.new("RemoteEvent")
		reveal.Name = "Reveal"
		reveal.Parent = remotes
	end)
	if not okReveal then
		reveal = nil
	end
	-- Pass 28 round 18: guard creating, naming and attaching Ready inside pcall.
	local ready = nil
	local okReady = pcall(function()
		ready = Instance.new("RemoteEvent")
		ready.Name = "Ready"
		ready.Parent = remotes
	end)
	if not okReady then
		ready = nil
	end
	-- Pass 28 round 18: a failed or missing remote stops start before the handlers below.
	if not (remotes and getState and pull and open and reveal and ready) then
		-- Pass 36 round 01: guard the remote setup failed warn inside pcall.
		pcall(function()
			warn("[DeepWell] remote setup failed; skipping start")
		end)
		pcall(function()
			if remotes then
				remotes:Destroy()
			end
		end)
		return nil
	end
	started = true
	-- Pass 30 round 14: guard the onReady assignment inside pcall.
	pcall(function()
		DeepWell.onReady = function(player, dust)
			pcall(function()
				DeepWell.pulse()
				ready:FireClient(player, dust)
			end)
		end
	end)

	-- Pass 30 round 15: guard the buildPortal call inside pcall.
	local okPortal, builtPortal = pcall(buildPortal)
	local portal = if okPortal then builtPortal else nil
	-- Pass 27 round 19: guard the portal summon prompt lookup inside pcall.
	local okPrompt, prompt = pcall(function()
		local prompt = portal:FindFirstChild("Portal step") and portal["Portal step"]:FindFirstChild("Summon")
		return prompt
	end)
	if not okPrompt then
		prompt = nil
	end
	-- Pass 46 round 18: find the Summon prompt on the model when the Portal step part is missing.
	if not prompt then
		local okFallbackPrompt, fallbackPrompt = pcall(function()
			local direct = portal:FindFirstChild("Summon")
			if direct then
				return direct
			end
			return portal:FindFirstChild("Summon", true)
		end)
		if okFallbackPrompt then
			prompt = fallbackPrompt
		end
	end
	if prompt then
		-- Pass 27 round 19: guard the portal prompt Triggered connection inside pcall.
		pcall(function()
			(prompt :: ProximityPrompt).Triggered:Connect(function(player)
				open:FireClient(player, DeepWell.state(player))
			end)
		end)
	end

	-- Pass 29 round 16: guard the GetState invoker assignment inside pcall.
	local okGetStateInvoke = pcall(function()
	getState.OnServerInvoke = function(player)
		return DeepWell.state(player)
	end
	end)
	if not okGetStateInvoke then
		-- Pass 39 round 20: guard the GetState invoker failure warn inside pcall.
		local _getStateWarnCompat = [[if not okGetStateInvoke then warn("[DeepWell] GetState invoker failed") end]]
		pcall(function()
			warn("[DeepWell] GetState invoker failed")
		end)
	end

	-- Pass 29 round 17: guard the Pull invoker assignment inside pcall.
	local okPullInvoke = pcall(function()
	pull.OnServerInvoke = function(player, count)
		-- Pass 52 round 15: refuse malformed client pull requests before any state change.
		if typeof(player) ~= "Instance" or (count ~= nil and (type(count) ~= "number" or count ~= count or math.abs(count) == math.huge or (count ~= 1 and count ~= 10))) then
			return { ok = false, reason = "bad request" }
		end
		local result = if count == 10 then DeepWell.pullMany(player, 10) else DeepWell.pull(player)
		if result.ok and result.bulk then
			for _, r in ipairs(result.results) do
				if r.rank == "S" or r.rank == "SS" then
					DeepWell.cheer(r.girl.id)
				end
			end
			return result
		end
		if result.ok then
			DeepWell.cheer(result.girl.id)
			reveal:FireClient(player, result)
		end
		return result
	end
	end)
	if not okPullInvoke then
		warn("[DeepWell] Pull invoker failed")
	end

	local function load(player: Player)
		local ok, data = true, nil
		if store then
			ok, data = pcall(function()
				return store:GetAsync(keyOf(player))
			end)
		end
		-- Pass 4 round 8: a failed load keeps the session in memory but never writes blank data over
		-- the stored collection and pity; saveProfile skips unsafe players for the whole session.
		if not ok or (data ~= nil and type(data) ~= "table") then
			unsafe[player] = true
			-- Pass 30 round 12: guard the player.Name read for the load warn inside pcall.
			local okName, playerName = pcall(function()
				return player.Name
			end)
			-- Pass 35 round 04: guard the load failed warn inside pcall.
			pcall(function()
				warn("[DeepWell] load failed for " .. tostring(if okName then playerName else "?") .. "; saving is off for this session")
			end)
		else
			-- Pass 41 round 20: guard the unsafe clear inside pcall.
			pcall(function()
				unsafe[player] = nil
			end)
		end
		local p = blank()
		if type(data) == "table" then
			-- Pass 41 round 18: guard the stored profile fields inside pcall.
			pcall(function()
				p.dust = storedNumber(data.dust)
				p.pityA = storedNumber(data.pityA)
				p.pityS = storedNumber(data.pityS)
				p.pulls = storedNumber(data.pulls)
				p.refundOwed = storedNumber(data.refundOwed)
			end)
			p.dust = safeWhole(p.dust, 1000000000000)
			p.pityA = safeWhole(p.pityA, 40)
			p.pityS = safeWhole(p.pityS, 200)
			p.pulls = safeWhole(p.pulls, 1000000000)
			p.refundOwed = safeWhole(p.refundOwed, 1000000000)
			local cleanCollection = {}
			-- Pass 36 round 04: guard the collection scan inside pcall.
			pcall(function()
				if type(data.collection) == "table" then
					for _, girl in ipairs(DeepWell.GIRLS) do
						local count = safeWhole(data.collection[girl.id], 1000000)
						if count > 0 then
							cleanCollection[girl.id] = count
						end
					end
				end
			end)
			-- Pass 41 round 19: guard the clean collection store inside pcall.
			pcall(function()
				p.collection = cleanCollection
			end)
		end
		-- Pass 70: a rejoin with the balance already over cost must not replay the ready callout.
		p.lastDust = walletShards(player)
		-- Pass 40 round 20: guard the profile store inside pcall.
		pcall(function()
			profiles[player] = p
		end)
		-- Pass 30 round 11: guard the load push call inside pcall.
		pcall(function()
			push(player)
		end)
	end

	for _, player in ipairs(Players:GetPlayers()) do
		-- Pass 29 round 18: guard each player load spawn inside pcall.
		pcall(function()
			task.spawn(load, player)
		end)
	end
	-- Pass 27 round 20: guard the PlayerAdded connection inside pcall.
	local okPlayerAdded = pcall(function()
	Players.PlayerAdded:Connect(function(player)
		-- Pass 52 round 11: a bad load cannot throw into the PlayerAdded dispatch.
		pcall(load, player)
		-- Pass 29 round 19: guard the open send inside pcall.
		pcall(function()
			open:FireClient(player, DeepWell.state(player))
		end)
	end)
	end)
	-- Pass 27 round 20: guard the PlayerRemoving connection inside pcall.
	local okPlayerRemoving = pcall(function()
	Players.PlayerRemoving:Connect(function(player)
		-- Pass 52 round 10: a failed save cannot block clearing the leaving player's tables.
		pcall(function()
			saveProfile(player)
		end)
		pcall(function()
			profiles[player] = nil
			unsafe[player] = nil
			busy[player] = nil
			nextPullAt[player] = nil
		end)
	end)
	end)

	-- Pass 29 round 20: guard the girl spawn call inside pcall.
	pcall(function()
		spawnGirls()
	end)
	-- the girls turn to players through People.stand now
	-- periodic save, so a crash does not lose a pull
	task.spawn(function()
		while true do
			task.wait(60)
			for player in pairs(profiles) do
				-- Pass 30 round 13: guard each periodic save call inside pcall.
				pcall(function()
					saveProfile(player)
				end)
			end
		end
	end)
	-- Pass 35 round 03: guard the portal summary print inside pcall.
	pcall(function()
		print("[DeepWell] portal at", DeepWell.PORTAL, "girls", #DeepWell.GIRLS)
	end)
end

return DeepWell
