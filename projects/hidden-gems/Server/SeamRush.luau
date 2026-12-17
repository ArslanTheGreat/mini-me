--!nonstrict
-- ServerScriptService/BetaServer/SeamRush
-- The thirty-second thrill: every five minutes a rich vein opens in one of the three tiers.
-- It is announced to every player, it glows and carries a tall gold beam, it pays triple Shards,
-- it takes three times the hits, and the core it drops is heavy until you bank it at the shop.
-- Nothing here touches the normal seams, the chain, the markers or the girls.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local SeamRush = {}

SeamRush.PERIOD = 300 -- every five minutes
SeamRush.OPEN = 90 -- open for ninety seconds
SeamRush.CLAIM = Vector3.new(4232, 3, 791) -- Marlow's shop counter
SeamRush.CLAIM_RADIUS = 14
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
SeamRush.PAY = Config.economy.rushPay
SeamRush.NAMES = { timber = "TIMBER WORKINGS", dark = "DARK BASALT", vault = "THE VAULT", village = "WELLMOUTH OUTCROP" }
-- set this before the first cycle and that exact spot is used, so a test can pick open ground
SeamRush.FIRST_SPOT = nil
SeamRush.SLOW = 0.8 -- the heavy core takes twenty percent of the walk speed

local active = nil
local lastTier = nil
local round = 0
local carrier = {} -- player -> { part = BasePart, speed = number, applied = number, character = Model, tier = string }

local cavernTiers: any = nil
local function tierById(id: string)
	for _, tier in ipairs(cavernTiers or {}) do
		if tier.id == id then
			return tier
		end
	end
	return nil
end

local function nodesFolder()
	return workspace:FindFirstChild("BETA_Nodes")
end

local function freeSpot(tierId: string): Vector3?
	local function finite(value)
		return type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge
	end
	if SeamRush.FIRST_SPOT then
		local spot = SeamRush.FIRST_SPOT
		SeamRush.FIRST_SPOT = nil
		if typeof(spot) == "Vector3" and spot.X == spot.X and spot.Y == spot.Y and spot.Z == spot.Z
			and math.abs(spot.X) ~= math.huge and math.abs(spot.Y) ~= math.huge and math.abs(spot.Z) ~= math.huge then
			return spot
		end
		return nil
	end
	local tier = tierById(tierId)
	if not tier then
		return nil
	end
	-- Pass 20 round 13: a tier with a NaN or infinite field must not produce a NaN rush spot.
	if not finite(tier.width) or not finite(tier.z0) or not finite(tier.z1) or not finite(tier.floor)
		or tier.width <= 10 or tier.z1 <= tier.z0 then
		return nil
	end
	local nodes = nodesFolder()
	local others = {}
	-- Pass 18 round 17: avoid every seam in the place, not only the legacy BETA_Nodes folder.
	local okSeams, Seams = pcall(function()
		return require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Seams"))
	end)
	if okSeams and Seams and type(Seams.models) == "function" then
		local okModels, models = pcall(function()
			return Seams.models()
		end)
		if okModels and type(models) == "table" then
			for _, m in ipairs(models) do
				if m:IsA("Model") then
					table.insert(others, m:GetPivot().Position)
				end
			end
		end
	end
	if nodes then
		for _, m in ipairs(nodes:GetChildren()) do
			if m:IsA("Model") and m:GetAttribute("Cavern") then
				table.insert(others, m:GetPivot().Position)
			end
		end
	end
	for _ = 1, 24 do
		local x = 4360 + (math.random() - 0.5) * (tier.width - 10)
		local z = tier.z0 + 10 + math.random() * math.max(4, (tier.z1 - tier.z0) - 20)
		local spot = Vector3.new(x, tier.floor, z)
		if not (finite(spot.X) and finite(spot.Y) and finite(spot.Z)) then
			continue
		end
		local clear = true
		for _, other in ipairs(others) do
			if (other - spot).Magnitude < 11 then
				clear = false
				break
			end
		end
		if clear then
			return spot
		end
	end
	return nil
end

-- ---------------------------------------------------------------- the announcement
local function publish(text: string, left: number, tierId: string, open: boolean)
	for _, player in ipairs(Players:GetPlayers()) do
		player:SetAttribute("Rush_Open", open)
		player:SetAttribute("Rush_Tier", tierId)
		player:SetAttribute("Rush_Name", text)
		player:SetAttribute("Rush_Left", math.max(0, math.floor(left)))
	end
end

local function publishCarry(player: Player, has: boolean)
	player:SetAttribute("Rush_Carry", has)
	player:SetAttribute("Rush_CarryText", if has then "HEAVY CORE - take it to Marlow's shop" else "")
end

-- ---------------------------------------------------------------- the beam and the glow
local function part(parent: Instance, name: string, size: Vector3, cf: CFrame, colour: Color3,
	material: Enum.Material?, extra)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = cf
	p.Color = colour
	p.Material = material or Enum.Material.SmoothPlastic
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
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

-- A rich vein of its own shape: a jagged dark boulder split by gold cracks, with a RUSH sign
-- standing in the rock. It reads as special from a hundred studs, unlike the flat tier seams.
local function buildVein(tierId: string, spot: Vector3): Model
	local m = Instance.new("Model")
	m.Name = "RushVein_" .. tierId
	local base = CFrame.new(spot)
	local rockColour = Color3.fromRGB(58, 50, 60)
	local rock = part(m, "Rush rock", Vector3.new(7.4, 5.6, 6.2), base * CFrame.new(0, 2.4, 0), rockColour, Enum.Material.Slate,
		{ CanQuery = true })
	part(m, "Rush chunk", Vector3.new(4.2, 3.4, 3.8), base * CFrame.new(-2.6, 1.4, 1.6) * CFrame.Angles(0, math.rad(24), math.rad(9)),
		rockColour, Enum.Material.Slate)
	part(m, "Rush chunk", Vector3.new(3.6, 3.0, 3.2), base * CFrame.new(2.9, 1.2, -1.2) * CFrame.Angles(0, math.rad(-31), math.rad(-7)),
		rockColour, Enum.Material.Slate)
	part(m, "Rush chunk", Vector3.new(2.4, 2.0, 2.2), base * CFrame.new(0.4, 5.4, 0.6) * CFrame.Angles(math.rad(18), 0, math.rad(14)),
		Color3.fromRGB(74, 62, 72), Enum.Material.Slate)
	-- the gold crack pattern, thin neon shards on the face of the rock
	local rng = Random.new(os.time() % 100000 + 7)
	for i = 1, 14 do
		local ang = rng:NextNumber(-1, 1)
		local x = rng:NextNumber(-2.6, 2.6)
		local y = rng:NextNumber(0.6, 4.6)
		local len = rng:NextNumber(1.6, 3.4)
		part(m, "Gold crack", Vector3.new(0.22, len, 0.16),
			base * CFrame.new(x, y, -3.1) * CFrame.Angles(0, 0, ang), Color3.fromRGB(190, 142, 66), Enum.Material.Neon)
	end
	-- the RUSH sign stands in the rock itself, leaning out at the walker
	local sign = part(m, "Rush sign rock", Vector3.new(5.4, 2.0, 0.3),
		base * CFrame.new(0, 6.4, -1.4) * CFrame.Angles(math.rad(-16), 0, 0), Color3.fromRGB(28, 22, 18), Enum.Material.SmoothPlastic,
		{ CanQuery = true })
	for _, face in ipairs({ Enum.NormalId.Front, Enum.NormalId.Back }) do
		local gui = Instance.new("SurfaceGui")
		gui.Face = face
		gui.CanvasSize = Vector2.new(540, 200)
		gui.Parent = sign
		local label = Instance.new("TextLabel")
		label.Size = UDim2.fromScale(1, 1)
		label.BackgroundTransparency = 1
		label.Font = Enum.Font.GothamBlack
		label.TextScaled = true
		label.TextColor3 = Color3.fromRGB(255, 214, 120)
		label.Text = "RUSH"
		label.Parent = gui
	end
	local glow = part(m, "Rush glow", Vector3.new(3.2, 3.2, 3.2), base * CFrame.new(0, 2.6, -2.2), Color3.fromRGB(190, 142, 76),
		Enum.Material.Neon, { Shape = Enum.PartType.Ball, Transparency = 0.7 })
	local light = Instance.new("PointLight")
	light.Color = Color3.fromRGB(190, 142, 76)
	light.Range = 14
	light.Brightness = 0.9
	light.Parent = glow
	_ = rock
	m.Parent = nodesFolder() or workspace
	return m
end

local function buildBeacon(model: Model, tierId: string): Model
	local holder = Instance.new("Model")
	holder.Name = "RushBeacon"
	local at = model:GetPivot().Position
	-- raised well above every roofline and nudged a few studs toward Wellmouth, so the spawn sees it
	local base = Vector3.new(at.X, at.Y, at.Z - 6)
	local pillar = part(holder, "Rush beam", Vector3.new(7, 340, 7), CFrame.new(base + Vector3.new(0, 170, 0)),
		Color3.fromRGB(190, 145, 70), Enum.Material.Neon, { Transparency = 0.55 })
	local light = Instance.new("PointLight")
	light.Color = Color3.fromRGB(190, 145, 70)
	light.Range = 36
	light.Brightness = 1.2
	light.Parent = pillar
	part(holder, "Rush cap", Vector3.new(11, 11, 11), CFrame.new(base + Vector3.new(0, 340, 0)),
		Color3.fromRGB(180, 146, 88), Enum.Material.Glass)
	local board = part(holder, "Rush sign", Vector3.new(18, 6, 0.4), CFrame.new(base + Vector3.new(0, 312, 0)),
		Color3.fromRGB(26, 22, 18), Enum.Material.SmoothPlastic)
	for _, face in ipairs({ Enum.NormalId.Front, Enum.NormalId.Back }) do
		local gui = Instance.new("SurfaceGui")
		gui.Face = face
		gui.CanvasSize = Vector2.new(640, 220)
		gui.Parent = board
		local label = Instance.new("TextLabel")
		label.Size = UDim2.fromScale(1, 1)
		label.BackgroundTransparency = 1
		label.Font = Enum.Font.GothamBlack
		label.TextScaled = true
		label.TextColor3 = Color3.fromRGB(255, 214, 120)
		label.Text = "RUSH"
		label.Parent = gui
	end
	holder.Parent = workspace
	_ = tierId
	return holder
end

-- ---------------------------------------------------------------- the heavy core
local function CoreReward(player: Player, tierId: string)
	local ok, paid = pcall(function()
		local Save = require(script.Parent:WaitForChild("Save"))
		local Mining = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Mining"))
		local kind = if tierId == "vault" then "tier2" elseif tierId == "dark" then "seam" else "tier1"
		local core = Mining.makeCore(kind, math.random(), math.random())
		-- Pass 6 round 19: use MiningService.addCores so the bag normalises string-keyed saves and
		-- enforces the 24-core cap instead of inserting a 25th core straight into the profile.
		local okMining, MiningService = pcall(function()
			return require(script.Parent:WaitForChild("MiningService"))
		end)
		if okMining and MiningService and type(MiningService.addCores) == "function" then
			local held = MiningService.addCores(player, core)
			if not held then
				Save.toast(player, "Bag is full")
				return false
			end
			Save.toast(player, "Banked a " .. tostring(core.label or "core"))
			return true
		end
		-- Fallback for a headless shim without MiningService: same normalise and cap rule.
		local profile = Save.profile(player)
		local list = type(profile.cores) == "table" and profile.cores or {}
		local arr = {}
		for _, v in pairs(list) do
			table.insert(arr, v)
		end
		if #arr >= 24 then
			Save.toast(player, "Bag is full")
			return false
		end
		table.insert(arr, core)
		profile.cores = arr
		Save.push(player)
		Save.toast(player, "Banked a " .. tostring(core.label or "core"))
		Save.save(player)
		return true
	end)
	return ok and paid == true
end

local bankCore: (Player) -> ()

-- Pass 4 round 10: one bank path for the shop, death and respawn. Pass 7 round 2: bank the
-- heavy core before clearing the carrier entry; a full bag keeps the core and carry state so the
-- player can free a slot and bank it on the next shop check instead of losing it.
local function bankHeld(player: Player, held, reason: string): boolean
	if not held or carrier[player] ~= held then
		return false
	end
	if not CoreReward(player, held.tier) then
		print(string.format("[Rush] %s kept the heavy core for retry (%s)", player.Name, reason))
		return false
	end
	carrier[player] = nil
	if held.diedConn then
		pcall(function()
			held.diedConn:Disconnect()
		end)
		held.diedConn = nil
	end
	if held.part and held.part.Parent then
		held.part:Destroy()
	end
	local ch = player.Character
	local humanoid = ch and ch:FindFirstChildOfClass("Humanoid")
	if held.character == ch and humanoid and math.abs(humanoid.WalkSpeed - held.applied) <= 0.05 then
		humanoid.WalkSpeed = held.speed
	end
	publishCarry(player, false)
	pcall(function()
		require(script.Parent:WaitForChild("GirlGear")).dropFromBank(player, held.tier)
	end)
	print(string.format("[Rush] %s banked the heavy core (%s), walk speed %.1f (carry %.1f, base %.1f)",
		player.Name, reason, if humanoid then humanoid.WalkSpeed else -1, held.applied, held.speed))
	return true
end

local function giveHeavyCore(player: Player, tierId: string)
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	local humanoid = ch and ch:FindFirstChildOfClass("Humanoid")
	if not root or not humanoid then
		-- Pass 12 round 19: a payout with no live character cannot carry the core; bank it directly
		-- instead of losing the heavy core after the triple Shards already landed.
		if CoreReward(player, tierId) then
			print(string.format("[Rush] %s banked the heavy core directly (%s)", player.Name, tierId))
		end
		return
	end
	if carrier[player] then
		bankCore(player)
		if carrier[player] then
			print(string.format("[Rush] %s still carries an unbanked heavy core, no second core given", player.Name))
			return
		end
	end
	local part = Instance.new("Part")
	part.Name = "RushCore"
	part.Size = Vector3.new(1.4, 1.4, 1.4)
	part.Material = Enum.Material.Neon
	part.Color = Color3.fromRGB(255, 200, 110)
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.Massless = true
	part.CFrame = (root :: BasePart).CFrame * CFrame.new(0, 2.7, -0.2)
	part.Parent = ch
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = root
	weld.Part1 = part
	weld.Parent = part
	local base = if humanoid.WalkSpeed > 1 then humanoid.WalkSpeed else 18
	local applied = base * SeamRush.SLOW
	-- Pass 7 round 19: one Died handler per carried core. It is stored on the carrier entry and
	-- disconnected on bank, so repeated heavy cores never stack handlers on the same character.
	local diedConn
	diedConn = humanoid.Died:Connect(function()
		local held = carrier[player]
		if held and held.character == ch and held.diedConn == diedConn then
			bankCore(player)
		end
	end)
	carrier[player] = { part = part, speed = base, applied = applied, character = ch, tier = tierId, diedConn = diedConn }
	humanoid.WalkSpeed = applied
	publishCarry(player, true)
	print(string.format("[Rush] %s carries the heavy core, walk speed %.1f (was %.1f, -20%%)", player.Name,
		humanoid.WalkSpeed, base))
end

bankCore = function(player: Player)
	bankHeld(player, carrier[player], "banked")
end

local function dropCarryPart(player: Player)
	local held = carrier[player]
	if held and held.diedConn then
		pcall(function()
			held.diedConn:Disconnect()
		end)
		held.diedConn = nil
	end
	if held and held.part and held.part.Parent then
		held.part:Destroy()
	end
end

-- ---------------------------------------------------------------- open and close
local function close(reason: string)
	if not active then
		return
	end
	local a = active
	active = nil
	publish("", 0, "", false)
	if a.model and a.model.Parent then
		a.model:Destroy()
	end
	if a.beacon and a.beacon.Parent then
		a.beacon:Destroy()
	end
	local left = os.clock() - a.openedAt
	print(string.format("[Rush] closed at +%.0f s (%s), tier %s", left, reason, a.tier))
end

function SeamRush.paid(player: Player, seam: Model)
	if not seam:GetAttribute("Rush") or seam:GetAttribute("RushPaid") then
		return false
	end
	local tierId = seam:GetAttribute("SeamTier") or "timber"
	local pay = SeamRush.PAY[tierId] or 30
	-- Pass 6 round 20: only mark RushPaid after the DeepWell payout succeeds; a failed payout leaves
	-- the seam open for a retry instead of losing the triple Shards forever.
	local beforeDust = tonumber(player:GetAttribute("DW_Shards")) or 0
	local ok, total = pcall(function()
		local DeepWell = require(script.Parent:WaitForChild("DeepWell"))
		return DeepWell.addDust(player, pay)
	end)
	if not (ok and type(total) == "number" and total > beforeDust) then
		print(string.format("[Rush] triple Shards payout failed for %s on %s; seam left open", player.Name, tierId))
		-- Pass 12 round 2: rearm the seam so its spent state and disabled prompt are cleared for a retry.
		pcall(function()
			local MiningService = require(script.Parent:WaitForChild("MiningService"))
			MiningService.rearm(seam)
		end)
		return false
	end
	seam:SetAttribute("RushPaid", true)
	-- Pass 12 round 7: restore the "Found a ..." toast the normal seam payout used to show.
	pcall(function()
		local Save = require(script.Parent:WaitForChild("Save"))
		Save.toast(player, "Found a heavy core")
	end)
	print(string.format("[Rush] triple Shards paid: %d for %s (3 x %d), Shards now %s", pay, player.Name, math.floor(pay / 3),
		tostring(total)))
	-- a rush is a seam, so it also pays Glimmer at the Config seam price
	pcall(function()
		local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
		require(script.Parent:WaitForChild("Wallet")).add(player, "glimmer", Config.economy.glimmerPerSeamCut, "rush seam")
	end)
	giveHeavyCore(player, tierId)
	pcall(function()
		local Guidance = require(script.Parent:WaitForChild("Guidance"))
		Guidance.seamBroke(player, tierId)
	end)
	return true
end

function SeamRush.openNow(forcedTier: string?)
	if active then
		return nil
	end
	local tierId = forcedTier
	if not tierId then
		local pool = { "timber", "dark", "vault" }
		if lastTier then
			local trimmed = {}
			for _, id in ipairs(pool) do
				if id ~= lastTier then
					table.insert(trimmed, id)
				end
			end
			pool = trimmed
		end
		tierId = pool[math.random(1, #pool)]
	end
	local tier = tierById(tierId)
	if not tier then
		print("[Rush] no such tier " .. tostring(tierId))
		return nil
	end
	local spot = freeSpot(tierId)
	if not spot then
		print("[Rush] no clear spot to open in " .. tostring(tierId))
		return nil
	end
	local baseHits = 4
	local model = buildVein(tierId, spot)
	local hits = baseHits * 3
	model:SetAttribute("Cavern", true)
	model:SetAttribute("SeamTier", tierId)
	model:SetAttribute("Spent", false)
	model:SetAttribute("Kind", if tierId == "vault" then "tier2" else if tierId == "dark" then "seam" else "tier1")
	model:SetAttribute("MineStr", 0)
	model:SetAttribute("Stage", 0)
	-- Pass 8 round 17: a fresh rush seam starts INTACT and carries no old crack marks or hit number.
	model:SetAttribute("StageName", "INTACT")
	model:SetAttribute("DamageStage", 0)
	model:SetAttribute("LastHitPoints", nil)
	local oldCracks = model:FindFirstChild("Cracks")
	if oldCracks then
		oldCracks.Parent = nil
	end
	model:SetAttribute("Hits", hits)
	model:SetAttribute("Pick", 1)
	model:SetAttribute("PaidDust", false)
	model:SetAttribute("RushPaid", false)
	model:SetAttribute("Rush", true)
	model:SetAttribute("RushPay", SeamRush.PAY[tierId] or 30)
	model:SetAttribute("Regrow", 99999)
	local rock = model:FindFirstChild("Rush rock")
	if rock and rock:IsA("BasePart") then
		local prompt = Instance.new("ProximityPrompt")
		prompt.Name = "RushPrompt"
		prompt.ActionText = "Rush"
		prompt.ObjectText = "Rich vein"
		prompt.HoldDuration = 0
		prompt.MaxActivationDistance = 14
		prompt.RequiresLineOfSight = false
		prompt.Parent = rock
		prompt.Triggered:Connect(function(player)
			local ok = pcall(function()
				local MiningService = require(script.Parent:WaitForChild("MiningService"))
				MiningService._hit(player, model)
			end)
			_ = ok
			task.defer(function()
				if model.Parent and model:GetAttribute("Spent") then
					SeamRush.paid(player, model)
				end
			end)
		end)
	end
	local beacon = buildBeacon(model, tierId)
	round += 1
	lastTier = tierId
	active = {
		model = model,
		beacon = beacon,
		tier = tierId,
		openedAt = os.clock(),
		hits = hits,
		pay = SeamRush.PAY[tierId] or 30,
		round = round,
		left = SeamRush.OPEN,
	}
	local name = SeamRush.NAMES[tierId] or tierId
	publish(string.format("RUSH - %s", name), SeamRush.OPEN, tierId, true)
	print(string.format("[Rush] open at %s, round %d, tier %s at %.0f,%.0f,%.0f, %d hits (3 x %d), pays %d, open for %d s",
		os.date("%H:%M:%S"), round, tierId, spot.X, spot.Y, spot.Z, hits, baseHits, active.pay, SeamRush.OPEN))
	return active
end

function SeamRush.report(): string
	if not active then
		return "rush closed"
	end
	local left = SeamRush.OPEN - (os.clock() - active.openedAt)
	return string.format("rush open tier=%s hits=%d pay=%d left=%.0f s round=%d", active.tier, active.hits, active.pay, left, active.round)
end

-- ---------------------------------------------------------------- the loops
local started = false

function SeamRush.start(cavern)
	if started then
		return
	end
	if cavern and cavern.TIERS then
		cavernTiers = cavern.TIERS
	end
	if not cavernTiers then
		return
	end
	started = true
	Players.PlayerRemoving:Connect(function(player)
		dropCarryPart(player)
		carrier[player] = nil
	end)
	pcall(function()
		local Guidance = require(script.Parent:WaitForChild("Guidance"))
		_ = Guidance
	end)
	task.spawn(function()
		-- the beam breathes the whole time it is open
		while true do
			task.wait(0.6)
			if active and active.beacon and active.beacon.Parent then
				local beam = active.beacon:FindFirstChild("Rush beam")
				if beam then
					TweenService:Create(beam, TweenInfo.new(0.55, Enum.EasingStyle.Sine), {
						Transparency = if beam.Transparency > 0.5 then 0.45 else 0.62,
					}):Play()
				end
			end
		end
	end)
	task.spawn(function()
		-- os.clock() is the whole session's uptime, so count from now, not from zero
		local nextAt = os.clock() + SeamRush.PERIOD
		while true do
			task.wait(1)
			local now = os.clock()
			if active then
				active.left = SeamRush.OPEN - (now - active.openedAt)
				publish(string.format("RUSH - %s", SeamRush.NAMES[active.tier] or active.tier), active.left, active.tier, true)
				if active.left <= 0 then
					close("the window ran out")
				end
			elseif now >= nextAt then
				local opened = SeamRush.openNow()
				nextAt = now + SeamRush.PERIOD
				_ = opened
			end
		end
	end)
	task.spawn(function()
		-- carrying: a bank at the shop, and the carry weight is checked again each half second
		while true do
			task.wait(0.5)
			for player, held in pairs(carrier) do
				local ch = player.Character
				local root = ch and ch:FindFirstChild("HumanoidRootPart")
									if not root or not ch or ch ~= held.character or not held.part or not held.part.Parent then
						-- Pass 4 round 10: a respawn or lost part banks the core once instead of dropping it.
						bankCore(player)
					else
					-- Do not rewrite WalkSpeed here: crouch and other systems may own it now.
					if ((root :: BasePart).Position - SeamRush.CLAIM).Magnitude <= SeamRush.CLAIM_RADIUS then
						bankCore(player)
					end
				end
			end
		end
	end)
	-- a small hook so a Studio session can open, read and close the real running round
	local store = game:GetService("ServerStorage")
	local old = store:FindFirstChild("RushControl")
	if old then
		old:Destroy()
	end
	local control = Instance.new("Folder")
	control.Name = "RushControl"
	local openFn = Instance.new("BindableFunction")
	openFn.Name = "Open"
	openFn.OnInvoke = function(tierId)
		return SeamRush.openNow(if type(tierId) == "string" and tierId ~= "" then tierId else nil)
	end
	openFn.Parent = control
	local reportFn = Instance.new("BindableFunction")
	reportFn.Name = "Report"
	reportFn.OnInvoke = function()
		return SeamRush.report()
	end
	reportFn.Parent = control
	local closeFn = Instance.new("BindableFunction")
	closeFn.Name = "Close"
	closeFn.OnInvoke = function()
		close("closed by hand")
		return "closed"
	end
	closeFn.Parent = control
	local openAt = Instance.new("BindableFunction")
	openAt.Name = "OpenAt"
	openAt.OnInvoke = function(tierId, spot)
		if active then
			close("closed by hand")
		end
		SeamRush.FIRST_SPOT = spot
		return SeamRush.openNow(if type(tierId) == "string" and tierId ~= "" then tierId else "village")
	end
	openAt.Parent = control
	control.Parent = store
	print(string.format("[Rush] seam rush ready, opens every %d s for %d s, triple pay %d/%d/%d", SeamRush.PERIOD,
		SeamRush.OPEN, SeamRush.PAY.timber, SeamRush.PAY.dark, SeamRush.PAY.vault))
	print("[Rush] next opens in " .. tostring(SeamRush.PERIOD) .. " s")
end

return SeamRush
