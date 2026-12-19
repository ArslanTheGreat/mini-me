--!nonstrict
-- ServerScriptService/BetaServer/MineLife
-- Life in the mine. Three harmless critters walk their tiers, a burrowing worm pops up near a
-- seam you break and a pair of cave bats swoop in the vault. They chip a small health bar and
-- knock you back; they never kill. Your swing hits them, a pulled girl helps you fight.
-- Nothing here touches Wellmouth geometry.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MineLife = {}

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
local PickaxeLadder = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeLadder"))
local DUST = Config.economy.creatureShards
local HP = { beetle = 60, moth = 40, crab = 80, worm = 120, bat = 45 }
-- the same rank colours as the seams and the cards
local RANK = {
	C = Color3.fromRGB(206, 212, 214),
	B = Color3.fromRGB(138, 206, 120),
	A = Color3.fromRGB(78, 224, 230),
	S = Color3.fromRGB(176, 132, 242),
	SS = Color3.fromRGB(255, 255, 255),
}
local TIER_RANK = { timber = "C", dark = "B", vault = "S" }
local RESPAWN = 45
local SWING_DAMAGE = 34
local SWING_REACH = 11
local MAX_HEALTH = 100

local P = {
	mint = Color3.fromRGB(150, 226, 190),
	coral = Color3.fromRGB(242, 126, 110),
	butter = Color3.fromRGB(252, 214, 118),
	sky = Color3.fromRGB(148, 208, 246),
	cream = Color3.fromRGB(250, 244, 230),
	honey = Color3.fromRGB(228, 178, 106),
	slate = Color3.fromRGB(176, 186, 196),
	stone = Color3.fromRGB(206, 212, 214),
	eye = Color3.fromRGB(38, 34, 40),
}

local alive = {} -- every creature: { model = Model, kind = string, tier = string, ... }
local swingAt = {}
local assists = {} -- player -> Model
local lastHit = {}
local dustDropped = 0
local CavernRef = nil
local spawned = 0

local function part(parent, name, size, cf, color, material, extra)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = material or Enum.Material.SmoothPlastic
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	if extra then
		for k, v in pairs(extra) do
			p[k] = v
		end
	end
	p.Parent = parent
	return p
end

local function sphere(parent, name, size, cf, color, material)
	local p = part(parent, name, size, cf, color, material)
	p.Shape = Enum.PartType.Ball
	return p
end

-- ---------------------------------------------------------------- critters
local function buildBeetle(cf: CFrame): Model
	local m = Instance.new("Model")
	m.Name = "RockBeetle"
	local body = sphere(m, "Body", Vector3.new(2.2, 1.4, 2.6), cf, P.honey, Enum.Material.SmoothPlastic)
	m.PrimaryPart = body
	part(m, "Shell", Vector3.new(2.3, 0.7, 2.4), cf * CFrame.new(0, 0.5, 0), P.coral, Enum.Material.SmoothPlastic)
	part(m, "Shell seam", Vector3.new(0.16, 0.2, 2.3), cf * CFrame.new(0, 0.9, 0), P.cream)
	sphere(m, "Head", Vector3.new(1.1, 1.0, 1.0), cf * CFrame.new(0, -0.1, -1.4), P.honey)
	for _, side in ipairs({ -1, 1 }) do
		sphere(m, "Eye", Vector3.new(0.3, 0.3, 0.3), cf * CFrame.new(side * 0.3, 0.15, -1.75), P.eye)
		part(m, "Antenna", Vector3.new(0.12, 1.0, 0.12), cf * CFrame.new(side * 0.35, 0.7, -1.7) * CFrame.Angles(math.rad(-30), 0, math.rad(side * 16)), P.butter)
		for _, legZ in ipairs({ -0.7, 0.7 }) do
			part(m, "Leg", Vector3.new(0.9, 0.18, 0.18), cf * CFrame.new(side * 1.3, -0.55, legZ) * CFrame.Angles(0, 0, math.rad(side * 22)), P.honey)
		end
	end
	m:SetAttribute("Kind", "beetle")
	return m
end

local function buildMoth(cf: CFrame): Model
	local m = Instance.new("Model")
	m.Name = "GlowMoth"
	local body = sphere(m, "Body", Vector3.new(0.9, 0.8, 1.6), cf, P.cream)
	m.PrimaryPart = body
	part(m, "Glow", Vector3.new(0.55, 0.55, 0.55), cf * CFrame.new(0, 0, 0.7), P.butter, Enum.Material.Neon)
	local light = Instance.new("PointLight")
	light.Range = 9
	light.Brightness = 1.1
	light.Color = P.butter
	light.Parent = body
	for _, side in ipairs({ -1, 1 }) do
		part(m, "Wing", Vector3.new(1.7, 0.12, 1.1), cf * CFrame.new(side * 0.9, 0.2, 0) * CFrame.Angles(0, math.rad(side * 18), math.rad(side * 12)), P.sky, Enum.Material.SmoothPlastic, { Transparency = 0.25 })
		sphere(m, "Eye", Vector3.new(0.22, 0.22, 0.22), cf * CFrame.new(side * 0.25, 0.15, -0.8), P.eye)
	end
	part(m, "Antenna", Vector3.new(0.08, 0.7, 0.08), cf * CFrame.new(0, 0.5, -0.8) * CFrame.Angles(math.rad(-24), 0, 0), P.coral)
	m:SetAttribute("Kind", "moth")
	return m
end

local function buildCrab(cf: CFrame): Model
	local m = Instance.new("Model")
	m.Name = "CrystalCrab"
	local body = sphere(m, "Body", Vector3.new(2.6, 1.4, 2.2), cf, P.sky, Enum.Material.Glass)
	body.Transparency = 0.15
	m.PrimaryPart = body
	part(m, "Shell", Vector3.new(2.2, 0.9, 2.0), cf * CFrame.new(0, 0.55, 0), P.mint, Enum.Material.SmoothPlastic, { Transparency = 0.05 })
	sphere(m, "Crystal", Vector3.new(0.7, 1.2, 0.7), cf * CFrame.new(0, 1.2, 0), P.sky, Enum.Material.Neon)
	for _, side in ipairs({ -1, 1 }) do
		part(m, "Eye stalk", Vector3.new(0.2, 0.8, 0.2), cf * CFrame.new(side * 0.6, 0.8, -0.9), P.mint)
		sphere(m, "Eye", Vector3.new(0.36, 0.36, 0.36), cf * CFrame.new(side * 0.6, 1.25, -0.9), P.eye)
		part(m, "Claw", Vector3.new(1.0, 0.6, 1.3), cf * CFrame.new(side * 1.6, -0.1, -0.6), P.mint, Enum.Material.SmoothPlastic)
		for _, legZ in ipairs({ -0.6, 0.4 }) do
			part(m, "Leg", Vector3.new(1.0, 0.2, 0.2), cf * CFrame.new(side * 1.5, -0.5, legZ) * CFrame.Angles(0, 0, math.rad(side * 26)), P.mint)
		end
	end
	m:SetAttribute("Kind", "crab")
	return m
end

local function buildBat(cf: CFrame): Model
	local m = Instance.new("Model")
	m.Name = "CaveBat"
	local body = sphere(m, "Body", Vector3.new(1.0, 0.9, 1.4), cf, Color3.fromRGB(86, 74, 96))
	m.PrimaryPart = body
	for _, side in ipairs({ -1, 1 }) do
		part(m, "Wing", Vector3.new(1.8, 0.1, 1.0), cf * CFrame.new(side * 1.1, 0.2, 0) * CFrame.Angles(0, math.rad(side * 22), math.rad(side * 14)), P.sky, Enum.Material.SmoothPlastic, { Transparency = 0.3 })
		sphere(m, "Ear", Vector3.new(0.3, 0.5, 0.3), cf * CFrame.new(side * 0.3, 0.6, -0.2), Color3.fromRGB(86, 74, 96))
		sphere(m, "Eye", Vector3.new(0.2, 0.2, 0.2), cf * CFrame.new(side * 0.25, 0.1, -0.65), P.butter, Enum.Material.Neon)
	end
	m:SetAttribute("Kind", "bat")
	return m
end

local function buildWorm(cf: CFrame): Model
	local m = Instance.new("Model")
	m.Name = "BurrowWorm"
	local body = sphere(m, "Body", Vector3.new(1.8, 1.6, 1.8), cf, P.coral, Enum.Material.SmoothPlastic)
	m.PrimaryPart = body
	m.PrimaryPart = body
	for i = 1, 3 do
		local seg = sphere(m, "Segment", Vector3.new(1.5 - i * 0.25, 1.3 - i * 0.18, 1.5 - i * 0.25),
			cf * CFrame.new(0, -i * 0.7, i * 0.18), P.coral, Enum.Material.SmoothPlastic)
		seg.Transparency = i * 0.12
	end
	for _, side in ipairs({ -1, 1 }) do
		sphere(m, "Eye", Vector3.new(0.34, 0.34, 0.34), cf * CFrame.new(side * 0.45, 0.45, -0.75), P.eye)
		sphere(m, "Cheek", Vector3.new(0.4, 0.3, 0.2), cf * CFrame.new(side * 0.7, 0.15, -0.6), P.butter)
	end
	part(m, "Mouth", Vector3.new(0.9, 0.22, 0.2), cf * CFrame.new(0, 0.05, -0.9), P.cream)
	m:SetAttribute("Kind", "worm")
	return m
end

-- ---------------------------------------------------------------- bookkeeping
local function note(kind: string, model: Model, tier: string)
	table.insert(alive, { model = model, kind = kind, tier = tier, hp = HP[kind], base = model:GetPivot(), hitAt = 0 })
	model:SetAttribute("HP", HP[kind])
	model:SetAttribute("MaxHP", HP[kind])
	model:SetAttribute("Rank", TIER_RANK[tier] or "S")
	if not model:FindFirstChild("BibleRim") and not model:FindFirstChild("Rim") then
		local h = Instance.new("Highlight")
		h.Name = "BibleRim"
		h.FillTransparency = 1
		h.OutlineColor = RANK[TIER_RANK[tier] or "S"]
		h.OutlineTransparency = 0.1
		h.Parent = model
	end
end

local function countLive()
	local per = {}
	for _, c in ipairs(alive) do
		per[c.kind] = (per[c.kind] or 0) + 1
	end
	local bits = {}
	for _, k in ipairs({ "beetle", "moth", "crab", "bat", "worm" }) do
		table.insert(bits, k .. "=" .. tostring(per[k] or 0))
	end
	return #alive, table.concat(bits, " ")
end

MineLife.MIN_HEALTH = 10

-- Forward declarations: playerHit and the creature body call these, and both are defined further
-- down this file. Without these, the calls below would read a global that does not exist.
local hitCreature
local buildCreature

-- Pass 84: the player's own hit, reachable. This is the same damage() the swing uses, including
-- the fight bond, so a test can drive it without a direct addBond call.
function MineLife.playerHit(player: Player, model: Model, amount: number?)
	-- Pass 26 round 16: a non-Instance player must not be read for its character.
	if typeof(player) ~= "Instance" then
		return false, "no player"
	end
	-- Pass 5 round 7: a dead player cannot hit a creature through the public hook.
	local ch = player and player.Character
	-- Pass 43 round 20: a non-Instance character must not be walked for a Humanoid.
	if ch ~= nil and typeof(ch) ~= "Instance" then
		ch = nil
	end
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	if ch and (not hum or (type(hum.Health) == "number" and hum.Health <= 0)) then
		return false, "dead player"
	end
	-- Pass 23 round 12: a NaN or infinite Health body is not a living player.
	if ch and hum and type(hum.Health) == "number" and (not (hum.Health > 0) or math.abs(hum.Health) == math.huge) then
		return false, "dead player"
	end
	for i, c in ipairs(alive) do
		if c.model == model then
			hitCreature(i, amount or 8, player, player.Name)
			return true, string.format("%s hit %s", player.Name, c.kind)
		end
	end
	return false, "not a live creature"
end

function MineLife.report()
	local n, bits = countLive()
	return string.format("live=%d %s Shards_dropped=%d", n, bits, dustDropped)
end

-- ---------------------------------------------------------------- the picture is the truth
local function flash(model: Model)
	-- Pass 46 round 19: a non-Instance model must not be walked for descendants.
	if typeof(model) ~= "Instance" then
		return
	end
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") then
			local c = d.Color
			d.Color = Color3.fromRGB(255, 255, 255)
			task.delay(0.09, function()
				if d.Parent then
					d.Color = c
				end
			end)
		end
	end
end

local function fadeOut(model: Model)
	-- Pass 46 round 20: a non-Instance model must not be walked for descendants or destroyed.
	if typeof(model) ~= "Instance" then
		return
	end
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") and d.Name ~= "Glow" then
			local tween = game:GetService("TweenService"):Create(d, TweenInfo.new(0.45), { Transparency = 1 })
			tween:Play()
		end
	end
	task.delay(0.5, function()
		model:Destroy()
	end)
end

function hitCreature(index: number, amount: number, player: Player?, by: string)
	local c = alive[index]
	if not c then return end
	-- Pass 6 round 11: a NaN or negative hit amount must not poison the creature HP.
	if type(amount) ~= "number" or not (amount > 0) then
		amount = 8
	end
	-- Pass 20 round 4: a positive infinite amount must not break a creature in one hit.
	if amount == math.huge then
		amount = 8
	end
	c.hp -= amount
	c.hitAt = os.clock()
	c.model:SetAttribute("HP", math.max(0, c.hp))
	flash(c.model)
	print(string.format("[MineLife] %s hit by %s for %d, hp %d", c.kind, by, amount, math.max(0, c.hp)))
	-- the fight side of the bond
	if player then
		local gok, GirlCards = pcall(function()
			return require(script.Parent:WaitForChild("GirlCards"))
		end)
		if gok and GirlCards then
			pcall(function()
				GirlCards.addBond(player, "pippa", nil, "fight")
			end)
		end
	end
	-- a small shove away from the hitter; rooted targets stay held in place
	-- Pass 35 round 16: a non-number, non-string HG_RootUntil must not be passed to tonumber.
	local rawRootUntil = c.model:GetAttribute("HG_RootUntil")
	if type(rawRootUntil) ~= "number" and type(rawRootUntil) ~= "string" then
		c.model:SetAttribute("HG_RootUntil", 0)
	end
	local rootedUntil = tonumber(c.model:GetAttribute("HG_RootUntil")) or 0
	-- Pass 6 round 12: a NaN root timer must not root a creature forever.
	if type(rootedUntil) ~= "number" or not (rootedUntil >= 0) then
		rootedUntil = 0
	end
	-- Pass 23 round 13: an infinite root timer must not root a creature forever.
	if rootedUntil == math.huge then
		rootedUntil = 0
	end
	if os.clock() >= rootedUntil then
		local pivot = c.model:GetPivot()
		-- Pass 22 round 20: a non-finite pivot or base position must not become a NaN shove.
		local pivotPosition, basePosition = pivot.Position, c.base.Position
		local shoveFinite = pivotPosition.X == pivotPosition.X and pivotPosition.Y == pivotPosition.Y and pivotPosition.Z == pivotPosition.Z
			and basePosition.X == basePosition.X and basePosition.Y == basePosition.Y and basePosition.Z == basePosition.Z
			and math.abs(pivotPosition.X) ~= math.huge and math.abs(pivotPosition.Y) ~= math.huge and math.abs(pivotPosition.Z) ~= math.huge
			and math.abs(basePosition.X) ~= math.huge and math.abs(basePosition.Y) ~= math.huge and math.abs(basePosition.Z) ~= math.huge
		if shoveFinite then
			-- Pass 5 round 5: measure before Unit so a zero-length shove cannot become NaN.
			local away = pivot.Position - c.base.Position
			if away.Magnitude < 0.1 then
				away = Vector3.new(0, 0, 1)
			else
				away = away.Unit
			end
			c.model:PivotTo(pivot * CFrame.new(away.X * 1.6, 0, away.Z * 1.6))
			c.base = c.model:GetPivot()
		end
	end
	if c.hp <= 0 then
		local idx = nil
		for i, other in ipairs(alive) do
			if other == c then
				idx = i
			end
		end
		if idx then
			table.remove(alive, idx)
		end
		fadeOut(c.model)
		if player then
			local DeepWell = nil
			pcall(function()
				DeepWell = require(script.Parent:WaitForChild("DeepWell"))
			end)
			if DeepWell then
				local drop = DUST[c.kind] or 2
				local total = DeepWell.addDust(player, drop)
				dustDropped += drop
				print(string.format("[MineLife] %s dropped %d Shards for %s, Shards now %d", c.kind, drop, player.Name, total))
				pcall(function()
					require(script.Parent:WaitForChild("GirlGear")).dropFromCreature(player, c.kind)
				end)
			end
		end
		print("[MineLife] down: " .. c.kind .. " | " .. MineLife.report())
		if player then
			pcall(function()
				require(script.Parent:WaitForChild("Guidance")).creatureDown(player)
			end)
		end
		-- a small gem in the creature's rank colour marks the drop
		local at = c.base.Position
		local gem = Instance.new("Part")
		gem.Name = "DustDrop"
		gem.Size = Vector3.new(0.8, 0.8, 0.8)
		gem.Shape = Enum.PartType.Ball
		gem.CFrame = CFrame.new(at.X, at.Y + 2, at.Z)
		gem.Color = RANK[TIER_RANK[c.tier] or "S"]
		gem.Material = Enum.Material.Neon
		gem.Anchored = true
		gem.CanCollide = false
		gem.CanQuery = false
		gem.Parent = workspace:FindFirstChild("VillageCavern") or workspace
		game:GetService("TweenService"):Create(gem, TweenInfo.new(0.7), { Transparency = 1, Size = Vector3.new(1.4, 1.4, 1.4) }):Play()
		task.delay(0.8, function()
			gem:Destroy()
		end)
		local kind, tier = c.kind, c.tier
		task.delay(RESPAWN, function()
			buildCreature(kind, tier)
			print(string.format("[MineLife] %s back in %s after %d s | %s", kind, tier, RESPAWN, MineLife.report()))
		end)
	end
end

-- ---------------------------------------------------------------- health
local function healthOf(player: Player): number
	-- Pass 38 round 16: a non-Instance player must not be read for health.
	if typeof(player) ~= "Instance" then
		return MAX_HEALTH
	end
	local h = player:GetAttribute("Mine_Health")
	-- Pass 6 round 13: a NaN health attribute must not poison the bar or the hurt math.
	if type(h) == "number" and h == h then
		-- Pass 20 round 6: an infinite Mine_Health must fall back to full, not poison the hurt math.
		if math.abs(h) ~= math.huge then
			-- Pass 33 round 08: a finite out-of-range health must clamp to the bar's own range.
			if h < MineLife.MIN_HEALTH then
				return MineLife.MIN_HEALTH
			end
			if h > MAX_HEALTH then
				return MAX_HEALTH
			end
			return h
		end
	end
	return MAX_HEALTH
end

local function hurt(player: Player, amount: number, from: Vector3)
	-- Pass 39 round 2: a non-Instance player must not be read for a character.
	if typeof(player) ~= "Instance" then
		return
	end
	local ch = player.Character
	-- Pass 42 round 20: a non-Instance character must not be read for its root.
	if ch and typeof(ch) ~= "Instance" then
		ch = nil
	end
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not root then return end
	-- Pass 25 round 14: a non-BasePart root must not be read for its Position.
	if not root:IsA("BasePart") then return end
	-- Pass 22 round 5: a non-finite root position or hit origin must not become a NaN knockback.
	local origin = root.Position
	if origin.X ~= origin.X or origin.Y ~= origin.Y or origin.Z ~= origin.Z
		or math.abs(origin.X) == math.huge or math.abs(origin.Y) == math.huge or math.abs(origin.Z) == math.huge then return end
	if typeof(from) ~= "Vector3" then return end
	if from.X ~= from.X or from.Y ~= from.Y or from.Z ~= from.Z
		or math.abs(from.X) == math.huge or math.abs(from.Y) == math.huge or math.abs(from.Z) == math.huge then return end
	-- Pass 5 round 4: a dead body takes no creature damage or knockback.
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	-- Pass 20 round 17: a non-number, NaN or infinite Health body must not take creature damage.
	if hum and (type(hum.Health) ~= "number" or hum.Health ~= hum.Health or math.abs(hum.Health) == math.huge) then return end
	if hum and type(hum.Health) == "number" and hum.Health <= 0 then return end
	-- Pass 6 round 14: a NaN or negative creature hit must not poison the health bar.
	if type(amount) ~= "number" or not (amount > 0) then return end
	-- Pass 20 round 5: a positive infinite amount must not drop the bar to the floor in one hit.
	if amount == math.huge then return end
	-- a creature chips the bar and knocks you back, it never kills: the floor is 10
	local hp = math.max(10, healthOf(player) - amount)
	player:SetAttribute("Mine_Health", hp)
	player:SetAttribute("Mine_LastHit", os.clock())
	lastHit[player] = os.clock()
	local push = (origin - from)
	if push.Magnitude < 0.1 then
		push = Vector3.new(0, 0, 1)
	end
	-- Pass 33 round 07: a purely vertical hit leaves a zero flat vector, so guard the flat Unit.
	local flatPush = Vector3.new(push.X, 0, push.Z)
	if flatPush.Magnitude < 0.1 then
		flatPush = Vector3.new(0, 0, 1)
	end
	push = flatPush.Unit * 26 + Vector3.new(0, 9, 0)
	local ok = pcall(function()
		(root :: BasePart).AssemblyLinearVelocity = push
	end)
	if not ok then
		pcall(function()
							(root :: any).Velocity = push
		end)
	end
	print(string.format("[MineLife] %s hit, health %d, knocked back", player.Name, hp))
end

local function resetVitals(player: Player)
	-- Pass 41 round 04: a non-Instance player must not be read for SetAttribute.
	if typeof(player) ~= "Instance" then
		return
	end
	player:SetAttribute("Mine_Health", MAX_HEALTH)
	player:SetAttribute("Mine_LastHit", 0)
	lastHit[player] = nil
	-- Pass 11 round 16: the swing clock belongs to the old life too, so a respawned player can swing
	-- at once instead of waiting out the cooldown from before the death.
	swingAt[player] = nil
	-- Pass 7 round 20: a refusal from the old life must not stick on the respawned player.
	player:SetAttribute("HG_LastRefusal", nil)
	-- Pass 8 round 20: old swing timing attributes must not stick on the respawned player.
	player:SetAttribute("Mine_SwingAt", nil)
	player:SetAttribute("Mine_HitWall", nil)
end

local function startHealthLoop()
	task.spawn(function()
		while true do
			task.wait(0.5)
			for _, player in ipairs(Players:GetPlayers()) do
				local hp = healthOf(player)
				local last = lastHit[player] or 0
				if hp < MAX_HEALTH and os.clock() - last > 4 then
					player:SetAttribute("Mine_Health", math.min(MAX_HEALTH, hp + 4))
				end
			end
		end
	end)
end

-- ---------------------------------------------------------------- the girls help
local function ownedGirl(player: Player): Model?
	local DeepWell = nil
	pcall(function()
		DeepWell = require(script.Parent:WaitForChild("DeepWell"))
	end)
	if not DeepWell then return nil end
	local state = DeepWell.state(player)
	-- Pass 25 round 12: a non-table DeepWell state or collection must not error the girl scan.
	if type(state) ~= "table" or type(state.collection) ~= "table" then
		return nil
	end
	local folder = workspace:FindFirstChild("DeepWellGirls")
	if not folder then return nil end
	for _, id in ipairs({ "fighter", "miner" }) do
		-- Pass 33 round 09: a non-number collection count must not error the > compare.
		local owned = state.collection[id]
		if type(owned) == "number" and owned == owned and owned > 0 then
			local src = folder:FindFirstChild("Girl_" .. id)
			if src then return src end
		end
	end
	return nil
end

local function sendAssist(player: Player, at: Vector3, tier: string)
	-- Pass 24 round 20: a non-finite assist position must not build a NaN lookAt or step loop.
	if typeof(at) ~= "Vector3" or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z
		or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	if assists[player] and assists[player].Parent then
		return
	end
	local src = ownedGirl(player)
	if not src then return end
	local model = src:Clone()
	model.Name = "Assist_" .. src.Name
	model:SetAttribute("Assist", true)
	local folder = workspace:FindFirstChild("MineAssist")
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "MineAssist"
		folder.Parent = workspace
	end
	model.Parent = folder
	local side = Vector3.new(4, 0, 4)
	model:PivotTo(CFrame.lookAt(at + side, at))
	assists[player] = model
	print(string.format("[MineLife] %s steps in near the %s seam", model.Name, tier))

	task.spawn(function()
		local t = 0
		local swings = 0
		while model.Parent and t < 14 do
			t += 0.25
			-- step toward the nearest creature, then swing
			local nearest, best = nil, 1e9
			for _, c in ipairs(alive) do
				local d = (c.model:GetPivot().Position - model:GetPivot().Position).Magnitude
				if d < best then
					nearest, best = c, d
				end
			end
			if nearest then
				local target = nearest.model:GetPivot().Position
				local mine = model:GetPivot().Position
				if best > 5 then
					local step = (target - mine).Unit * 0.55
					model:PivotTo(CFrame.lookAt(mine + step, Vector3.new(target.X, mine.Y, target.Z)))
				else
					model:PivotTo(CFrame.lookAt(mine, Vector3.new(target.X, mine.Y, target.Z)))
					local arm = model:FindFirstChild("RightArm") or model:FindFirstChild("Pick handle")
					if arm and arm:IsA("BasePart") then
						local home = arm.CFrame
						arm.CFrame = home * CFrame.Angles(math.rad(-55), 0, 0)
						task.delay(0.18, function()
							if arm.Parent then
								arm.CFrame = home
							end
						end)
						if swings % 4 == 0 then
							for i, c in ipairs(alive) do
								if c == nearest then
									hitCreature(i, 15, player, model.Name)
								end
							end
						end
						swings += 1
					end
				end
			end
			task.wait(0.25)
		end
		if model.Parent then
			model:Destroy()
		end
		if assists[player] == model then
			assists[player] = nil
		end
	end)
end

-- ---------------------------------------------------------------- paths
local function loopCritter(creature, points: { Vector3 }, speed: number, hover: number, wobble: number)
	task.spawn(function()
		local total = 0
		for i = 1, #points do
			local a = points[i]
			local b = points[(i % #points) + 1]
			total += (b - a).Magnitude
		end
		total = math.max(1, total)
		local travelled = 0
		local t = 0
		while creature.model.Parent do
			local now = os.clock()
			-- Pass 39 round 3: a non-number, non-string HG_RootUntil must not be passed to tonumber.
			local rawRootUntil = creature.model:GetAttribute("HG_RootUntil")
			if type(rawRootUntil) ~= "number" and type(rawRootUntil) ~= "string" then
				creature.model:SetAttribute("HG_RootUntil", nil)
			end
			local rootUntil = tonumber(creature.model:GetAttribute("HG_RootUntil")) or 0
			-- Pass 35 round 17: a non-number, non-string HG_RootSlowUntil must not be passed to tonumber.
			local rawSlowUntil = creature.model:GetAttribute("HG_RootSlowUntil")
			if type(rawSlowUntil) ~= "number" and type(rawSlowUntil) ~= "string" then
				creature.model:SetAttribute("HG_RootSlowUntil", 0)
			end
			local slowUntil = tonumber(creature.model:GetAttribute("HG_RootSlowUntil")) or 0
			-- Pass 22 round 8: a non-finite slow timer must not hold the creature slow forever.
			if not slowUntil or slowUntil ~= slowUntil or math.abs(slowUntil) == math.huge then
				slowUntil = 0
			end
			-- Pass 23 round 14: an infinite root timer must not hold the creature in place forever.
			if not rootUntil or rootUntil ~= rootUntil or math.abs(rootUntil) == math.huge then
				rootUntil = 0
			end
			if now < rootUntil then
				-- held by Verdant roots: no movement while locked
			else
				local runSpeed = if now < slowUntil then speed * 0.6 else speed
				t += 1 / 30
				travelled = (travelled + runSpeed / 30) % total
				-- walk the closed loop by distance
				local run, from = 0, points[1]
				local to = points[2]
				for i = 1, #points do
					local a = points[i]
					local b = points[(i % #points) + 1]
					local len = (b - a).Magnitude
					if travelled >= run and travelled <= run + len then
						from = a
						to = b
						break
					end
					run += len
				end
				local len = math.max(0.001, (to - from).Magnitude)
				local k = math.clamp((travelled - run) / len, 0, 1)
				local pos = from:Lerp(to, k)
				local bob = math.sin(t * 3.4) * wobble
				pos = Vector3.new(pos.X, pos.Y + hover + bob, pos.Z)
				local look = Vector3.new(to.X, pos.Y, to.Z)
				if (look - pos).Magnitude < 0.5 then
					look = pos + Vector3.new(1, 0, 0)
				end
				creature.model:PivotTo(CFrame.lookAt(pos, look))
			end
			task.wait(1 / 30)
		end
	end)
end

local function tierPoints(tier, inset: number): { Vector3 }
	local x = 4360
	local z0 = tier.z0 + inset
	local z1 = tier.z1 - inset
	local y = tier.floor + 0.9
	local mid = x + (tier.width / 2 - inset)
	local low = x - (tier.width / 2 - inset)
	return {
		Vector3.new(low, y, z0),
		Vector3.new(mid, y, z0 + 6),
		Vector3.new(mid, y, z1),
		Vector3.new(low, y, z1 - 6),
	}
end

-- ---------------------------------------------------------------- combat hooks
local function swingReach(player: Player, dir: Vector3?): { number }
	-- Pass 41 round 13: a non-Instance player must not be read for a character.
	if typeof(player) ~= "Instance" then
		return {}
	end
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not root then return {} end
	-- Pass 25 round 13: a non-BasePart root must not be read for its Position.
	if not root:IsA("BasePart") then return {} end
	local origin = root.Position
	-- Pass 22 round 6: a non-finite root position must not make every offset NaN.
	if origin.X ~= origin.X or origin.Y ~= origin.Y or origin.Z ~= origin.Z
		or math.abs(origin.X) == math.huge or math.abs(origin.Y) == math.huge or math.abs(origin.Z) == math.huge then
		return {}
	end
	-- Pass 26 round 14: a non-Vector3 direction must fall back to the root look.
	if typeof(dir) ~= "Vector3" then
		dir = nil
	end
	local aim = dir
	if not aim or aim.Magnitude < 0.1 then
		aim = (root :: BasePart).CFrame.LookVector
	end
	-- Pass 20 round 19: a NaN or infinite aim must fall back to the root look before the flat Unit.
	if aim.X ~= aim.X or aim.Y ~= aim.Y or aim.Z ~= aim.Z or math.abs(aim.X) == math.huge or math.abs(aim.Y) == math.huge or math.abs(aim.Z) == math.huge then
		local look = (root :: BasePart).CFrame.LookVector
		aim = Vector3.new(look.X, 0, look.Z)
	end
	aim = Vector3.new(aim.X, 0, aim.Z)
	if aim.Magnitude < 0.1 then return {} end
	aim = aim.Unit
	local hits = {}
	for i, c in ipairs(alive) do
		local pos = c.model:GetPivot().Position
		local offset = pos - origin
		if offset.Magnitude <= SWING_REACH then
			local flat = Vector3.new(offset.X, 0, offset.Z)
			if flat.Magnitude < 0.1 or flat.Unit:Dot(aim) >= 0.1 then
				table.insert(hits, i)
			end
		end
	end
	return hits
end

-- Master's rule: a bare hand does nothing without a pickaxe in hand.
local function pickaxeInHand(player: Player): boolean
	-- Pass 28 round 15: a non-Instance player must not be read for its character.
	if typeof(player) ~= "Instance" then
		return false
	end
	local ch = player.Character
	-- Pass 38 round 18: a non-Instance character must not be walked for tools.
	if typeof(ch) ~= "Instance" then
		return false
	end
	if not ch then
		return false
	end
	for _, child in ipairs(ch:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" and child.Enabled ~= false then
			local handle = child:FindFirstChild("Handle")
			if handle and handle:IsA("BasePart") then
				-- Pass 22 round 7: a hidden pickaxe is not a pickaxe in hand.
				local visT, visM = handle.Transparency, handle.LocalTransparencyModifier
				if type(visT) == "number" and visT == visT and math.abs(visT) ~= math.huge and visT < 1
					and type(visM) == "number" and visM == visM and math.abs(visM) ~= math.huge and visM < 1 then
					return true
				end
			end
		end
	end
	return false
end

local function swingGap(player: Player): number
	-- Pass 28 round 16: a non-Instance player must not be read for its character.
	if typeof(player) ~= "Instance" then
		return PickaxeLadder.GAP_BASE
	end
	local ch = player.Character
	-- Pass 41 round 15: a non-Instance character must not be walked for tools.
	if ch and typeof(ch) ~= "Instance" then
		ch = nil
	end
	if ch then
		for _, child in ipairs(ch:GetChildren()) do
			if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
				local handle = child:FindFirstChild("Handle")
				if handle and handle:IsA("BasePart") then
					-- Pass 31 round 19: a non-number, non-string Cooldown must not be passed to tonumber.
					local rawCooldown = child:GetAttribute("Cooldown")
					if type(rawCooldown) ~= "number" and type(rawCooldown) ~= "string" then
						rawCooldown = nil
					end
					local cooldown = tonumber(rawCooldown)
					if cooldown and cooldown > 0 then
						return cooldown
					end
				end
			end
		end
	end
	-- Pass 3 round 17: fall back to the ladder gap for this pick, never a fixed sub-clip 0.35 s.
	-- Pass 4 round 5: the equipped pickaxe Tier is the authority; BETA_Pick is only the fallback.
	local gaps = Config.economy and Config.economy.toolSwingGap
	if type(gaps) == "table" and #gaps > 0 then
		local pick = nil
		local ch2 = player.Character
		-- Pass 41 round 15: a non-Instance character must not be walked for tools.
		if ch2 and typeof(ch2) ~= "Instance" then
			ch2 = nil
		end
		if ch2 then
			for _, child in ipairs(ch2:GetChildren()) do
				if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
					local key = child:GetAttribute("Tier")
					if type(key) == "string" and type(PickaxeLadder.byKey) == "function" then
						local _, keyPick = PickaxeLadder.byKey(key)
						if type(keyPick) == "number" then
							pick = keyPick
						end
					end
					break
				end
			end
		end
		if type(pick) ~= "number" then
			-- Pass 39 round 4: a non-number, non-string BETA_Pick must not be passed to tonumber.
			local rawPick = player:GetAttribute("BETA_Pick")
			if type(rawPick) ~= "number" and type(rawPick) ~= "string" then
				rawPick = nil
			end
			pick = tonumber(rawPick) or 1
		end
		-- Pass 26 round 15: a NaN or infinite BETA_Pick must read as the base pick.
		if type(pick) ~= "number" or pick ~= pick or math.abs(pick) == math.huge then
			pick = 1
		end
		local pickIndex = math.clamp(math.floor(pick), 1, #gaps)
		-- Pass 39 round 5: a non-number, non-string gap entry must not be passed to tonumber.
		local rawGap = gaps[pickIndex]
		if type(rawGap) ~= "number" and type(rawGap) ~= "string" then
			rawGap = nil
		end
		local fallback = tonumber(rawGap)
		if fallback and fallback > 0 then
			return fallback
		end
	end
	return PickaxeLadder.GAP_BASE
end

local swingWired = nil

local function startRemotes()
	-- PASS 314: KEEP THE FOLDER THE CLIENT ALREADY FOUND. Destroying and rebuilding it left every client
	-- holding a dead folder, so the arm swung and the Swing remote was nil. Reuse the folder, make only
	-- missing remotes, and wire the Swing listener once for each Swing event.
	local remotes = ReplicatedStorage:FindFirstChild("MineLifeRemotes")
	-- Pass 20 round 8: a same-named child that is not a Folder must not be used as the remotes folder.
	if remotes and not remotes:IsA("Folder") then
		remotes:Destroy()
		remotes = nil
	end
	if not remotes then
		remotes = Instance.new("Folder")
		remotes.Name = "MineLifeRemotes"
		remotes.Parent = ReplicatedStorage
	end
	local swing = remotes:FindFirstChild("Swing")
	-- Pass 6 round 1: a same-named child that is not a RemoteEvent must not break the Swing listener.
	if swing and not swing:IsA("RemoteEvent") then
		swing:Destroy()
		swing = nil
	end
	if not swing then
		swing = Instance.new("RemoteEvent")
		swing.Name = "Swing"
		swing.Parent = remotes
	end
	for _, name in ipairs({ "Impact", "Pickup", "CorePop" }) do
		local existing = remotes:FindFirstChild(name)
		if existing and not existing:IsA("RemoteEvent") then
			existing:Destroy()
			existing = nil
		end
		if not existing then
			local ev = Instance.new("RemoteEvent")
			ev.Name = name
			ev.Parent = remotes
		end
	end
	if swing == swingWired then
		return
	end
	swingWired = swing

	swing.OnServerEvent:Connect(function(player, dir)
		-- Master's rule: a bare hand does nothing without a pickaxe in hand.
		if not pickaxeInHand(player) then
			print("[MineLife] bare hand swing refused: no pickaxe in hand")
			return
		end
		-- Pass 4 round 2: a dead body cannot swing at creatures.
		local body = player.Character
		local bodyHum = body and body:FindFirstChildOfClass("Humanoid")
		if bodyHum and type(bodyHum.Health) == "number" and bodyHum.Health <= 0 then
			print("[MineLife] dead body swing refused")
			return
		end
		-- Pass 23 round 11: a NaN or infinite Health body cannot swing at creatures.
		if bodyHum and type(bodyHum.Health) == "number" and (not (bodyHum.Health > 0) or math.abs(bodyHum.Health) == math.huge) then
			print("[MineLife] dead body swing refused")
			return
		end
		-- Pass 33 round 10: a non-number Health body is not a living body either.
		if bodyHum and type(bodyHum.Health) ~= "number" then
			print("[MineLife] dead body swing refused")
			return
		end
		-- Pass 6 round 2: a seated or ragdolled body cannot swing at creatures.
		if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then
			print("[MineLife] seated or ragdolled swing refused")
			return
		end
		-- Pass 161: the seam hit moved to PhysicalMining, which binds its own listener on the same Swing remote.
		-- One swing, one strike, and a place with no MineLife still gets a hit and a reason when it is refused.
		local now = os.clock()
		if now - (swingAt[player] or -1) < swingGap(player) then return end
		swingAt[player] = now
		-- Pass 4 round 4: count only swings that pass the cooldown, not taps that were dropped.
		-- Pass 21 round 16: a corrupted Mine_Swings counter must not error or poison the count.
		-- Pass 39 round 6: a non-number, non-string Mine_Swings must not be passed to tonumber.
		local rawSwings = player:GetAttribute("Mine_Swings")
		if type(rawSwings) ~= "number" and type(rawSwings) ~= "string" then
			player:SetAttribute("Mine_Swings", nil)
		end
		local swings = tonumber(player:GetAttribute("Mine_Swings"))
		if not swings or swings ~= swings or swings < 0 or math.abs(swings) == math.huge then
			swings = 0
		end
		player:SetAttribute("Mine_Swings", math.floor(swings) + 1)
		-- Pass 4 round 3: only a Vector3 aim reaches swingReach; a malformed payload falls back to facing.
		if dir ~= nil and typeof(dir) ~= "Vector3" then
			dir = nil
		end
		local hits = swingReach(player, dir)
		local ch = player.Character
		local handPart = ch and (ch:FindFirstChild("Right Arm") or ch:FindFirstChild("HumanoidRootPart"))
		-- Pass 25 round 15: a non-BasePart arm or root must not be cast for the echo spot.
		if handPart and not handPart:IsA("BasePart") then
			handPart = nil
		end
		local spot = handPart and (handPart :: BasePart).Position or Vector3.new()
		local took = false
		-- Pass 5 round 6: hit from the end so a kill that removes a creature cannot shift the next index.
		for idx = #hits, 1, -1 do
			hitCreature(hits[idx], SWING_DAMAGE, player, "swing")
			took = true
		end
		if took then
			-- Pass 8 round 13: echo the landed creature swing to the other clients.
			for _, other in ipairs(Players:GetPlayers()) do
				if other ~= player then
					swing:FireClient(other, player.Name, spot, #hits > 0)
				end
			end
		end
		print(string.format("[MineLife] swing at %.0f,%.0f,%.0f hits %d", spot.X, spot.Y, spot.Z, #hits))
	end)
end

-- One builder for one critter. A respawn calls the same function, so a killed creature comes
-- back in the same tier after 45 seconds and the mine never goes dead.
function buildCreature(kind: string, tierId: string)
	if not CavernRef then return end
	local tier = nil
	for _, t in ipairs(CavernRef.TIERS) do
		if t.id == tierId then tier = t end
	end
	if not tier then return end
	local holder = workspace:FindFirstChild("VillageCavern") or workspace
	local model
	local points
	local speed, hover, wobble = 3.0, 0, 0.12
	if kind == "beetle" then
		model = buildBeetle(CFrame.new(4360, tier.floor + 1.6, tier.z0 + 22))
		points = tierPoints(tier, 6)
	elseif kind == "moth" then
		model = buildMoth(CFrame.new(4360 + (spawned % 5 - 2) * 4, tier.floor + 5, tier.z0 + 16))
		local c = Vector3.new(4360, tier.floor + 0.9, tier.z0 + 24)
		local r = 5 + (spawned % 3) * 1.5
		points = {}
		for k = 0, 5 do
			local ang = (k / 6) * math.pi * 2 + (spawned % 6)
			table.insert(points, c + Vector3.new(math.cos(ang) * r, 0, math.sin(ang) * r))
		end
		speed, hover, wobble = 2.6, 3.4, 0.5
	elseif kind == "crab" then
		model = buildCrab(CFrame.new(4360, tier.floor + 1.6, tier.z0 + 30))
		points = tierPoints(tier, 8)
		speed, hover, wobble = 2.4, 0.1, 0.14
	elseif kind == "bat" then
		model = buildBat(CFrame.new(4360 + (spawned % 2) * 3 - 4.5, tier.floor + 12, tier.z0 + 12))
		points = {
			Vector3.new(4352, tier.floor + 9, tier.z0 + 10),
			Vector3.new(4368, tier.floor + 4, tier.z0 + 30),
			Vector3.new(4352, tier.floor + 13, tier.z1 - 18),
			Vector3.new(4368, tier.floor + 6, tier.z1 - 30),
		}
		speed, hover, wobble = 8, 0, 0.8
	elseif kind == "worm" then
		model = buildWorm(CFrame.new(4360, tier.floor + 1.4, tier.z0 + 30))
		points = tierPoints(tier, 10)
		speed, hover, wobble = 1.6, 0, 0.2
	else
		return
	end
	spawned += 1
	model.Parent = holder
	note(kind, model, tierId)
	loopCritter(alive[#alive], points, speed, hover, wobble)
	return model
end

local function startAmbient(Cavern)
	CavernRef = Cavern
	buildCreature("beetle", "timber")
	for i = 1, 3 do
		buildCreature("moth", "dark")
	end
	buildCreature("crab", "vault")
	buildCreature("bat", "vault")
	buildCreature("bat", "vault")
	print("[MineLife] ambient up | " .. MineLife.report())
end

-- The worm: a break on a dark basalt seam calls it up, and a girl you own steps in.
local function startWorm(nodes, Cavern)
	local dark = nil
	for _, tier in ipairs(Cavern.TIERS) do
		if tier.id == "dark" then dark = tier end
	end
	if not dark then return end
	for _, seamModel in ipairs(nodes:GetChildren()) do
		if seamModel:IsA("Model") and seamModel:GetAttribute("SeamTier") == "dark" and not seamModel:GetAttribute("Pocket") then
			local prompt = seamModel:FindFirstChildWhichIsA("ProximityPrompt")
			if prompt then
				prompt.Triggered:Connect(function(player)
					task.delay(1.2, function()
						if not seamModel:GetAttribute("Spent") then return end
						local worms = 0
						for _, c in ipairs(alive) do
							if c.kind == "worm" then worms += 1 end
						end
						if worms >= 1 then return end
						local pivot = seamModel:GetPivot()
						local pos = pivot.Position + Vector3.new(0, -2.6, 0)
						local worm = buildWorm(CFrame.new(pos.X, dark.floor + 1.4, pos.Z + 4))
						worm.Parent = workspace:FindFirstChild("VillageCavern") or workspace
						note("worm", worm, "dark")
						worm:SetAttribute("WormState", "up")
						print(string.format("[MineLife] worm pops up near %s at %.0f,%.0f,%.0f", seamModel.Name, pos.X, dark.floor + 1.4, pos.Z + 4))
						sendAssist(player, worm:GetPivot().Position, "dark")
						task.spawn(function()
							local t = 0
							while worm.Parent and t < 12 do
								t += 0.5
								-- attack anyone close
								for _, other in ipairs(Players:GetPlayers()) do
									local ch = other.Character
									local root = ch and ch:FindFirstChild("HumanoidRootPart")
									-- Pass 36 round 14: a non-BasePart root must not be read for its Position in the worm attack.
									if root and not root:IsA("BasePart") then
										root = nil
									end
									if root and (root.Position - worm:GetPivot().Position).Magnitude < 8 then
										hurt(other, 8, worm:GetPivot().Position)
									end
								end
								local rise = math.sin(t * 2.2) * 0.8
								local here = worm:GetPivot().Position
								worm:PivotTo(CFrame.new(here.X, dark.floor + 1.4 + rise, here.Z))
								task.wait(0.5)
							end
							if worm.Parent then
								worm:SetAttribute("WormState", "down")
								print("[MineLife] worm burrows away | " .. MineLife.report())
								for i = #alive, 1, -1 do
									if alive[i] and alive[i].model == worm then
										table.remove(alive, i)
									end
								end
								fadeOut(worm)
							end
						end)
					end)
				end)
			end
		end
	end
end

-- The bats bite when you stand under them, on a cooldown.
local function startBatBites()
	task.spawn(function()
		while true do
			task.wait(0.6)
			for _, c in ipairs(alive) do
				local now = os.clock()
				local rawRootUntil = c.model:GetAttribute("HG_RootUntil")
				-- Pass 38 round 17: a non-number, non-string HG_RootUntil must not be passed to tonumber.
				if type(rawRootUntil) ~= "number" and type(rawRootUntil) ~= "string" then
					rawRootUntil = nil
				end
				local rootUntil = tonumber(rawRootUntil) or 0
				if c.kind == "bat" and os.clock() - c.hitAt > 2.2 and now >= rootUntil then
					for _, player in ipairs(Players:GetPlayers()) do
						local ch = player.Character
						local root = ch and ch:FindFirstChild("HumanoidRootPart")
						-- Pass 36 round 13: a non-BasePart root must not be read for its Position in bat bites.
						if root and not root:IsA("BasePart") then
							root = nil
						end
						if root and (root.Position - c.model:GetPivot().Position).Magnitude < 6 then
							c.hitAt = os.clock()
							hurt(player, 6, c.model:GetPivot().Position)
						end
					end
				end
			end
		end
	end)
end

local started = false

function MineLife.start(Cavern, nodes)
	-- Pass 4 round 15: a second start must not connect the player hooks twice.
	if started then
		return "MineLife already started"
	end
	-- Pass 5 round 3: a call without nodes must not lock the started guard forever.
	if not nodes then
		return "MineLife needs nodes"
	end
	started = true
	local holder = workspace:FindFirstChild("VillageCavern")
	if holder then
		local old = holder:FindFirstChild("MineLife")
		if old then old:Destroy() end
	end
	startRemotes()
	startHealthLoop()
	startAmbient(Cavern)
	pcall(function()
		startWorm(nodes, Cavern)
	end)
	startBatBites()
	local function watchPlayer(player: Player)
		resetVitals(player)
		player.CharacterAdded:Connect(function()
			resetVitals(player)
		end)
	end
	for _, player in ipairs(Players:GetPlayers()) do
		watchPlayer(player)
	end
	Players.PlayerAdded:Connect(watchPlayer)
	Players.PlayerRemoving:Connect(function(player)
		lastHit[player] = nil
		swingAt[player] = nil
		-- Pass 6 round 10: a leaving player's assist model must not stay in the world.
		local assist = assists[player]
		if assist then
			assists[player] = nil
			if assist.Parent then
				assist:Destroy()
			end
		end
	end)
	print("[MineLife] started | " .. MineLife.report())
end

return MineLife
