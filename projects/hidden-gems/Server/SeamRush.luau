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
local economy = if type(Config) == "table" and type(Config.economy) == "table" then Config.economy else {}
SeamRush.PAY = if type(economy.rushPay) == "table" then economy.rushPay else { timber = 30, dark = 45, vault = 75, village = 30 }
SeamRush.NAMES = { timber = "TIMBER WORKINGS", dark = "DARK BASALT", vault = "THE VAULT", village = "WELLMOUTH OUTCROP" }
-- Pickaxe progression: a deeper rush vein needs the matching pick, same floor as the cavern tiers.
SeamRush.PICK = { timber = 1, dark = 2, vault = 3, village = 1 }
-- set this before the first cycle and that exact spot is used, so a test can pick open ground
SeamRush.FIRST_SPOT = nil
SeamRush.SLOW = 0.8 -- the heavy core takes twenty percent of the walk speed

local active = nil
local lastTier = nil
local round = 0
local started = false
local carrier = {} -- player -> { part = BasePart, speed = number, applied = number, character = Model, tier = string }

local cavernTiers: any = nil
local function tierById(id: string)
	if type(cavernTiers) ~= "table" then
		return nil
	end
	for _, tier in ipairs(cavernTiers) do
		if type(tier) == "table" and tier.id == id then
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
		return type(value) == "number" and value == value and math.abs(value) ~= math.huge
	end
	if SeamRush.FIRST_SPOT then
		local spot = SeamRush.FIRST_SPOT
		SeamRush.FIRST_SPOT = nil
		if typeof(spot) == "Vector3" and finite(spot.X) and finite(spot.Y) and finite(spot.Z) then
			return spot
		end
	end
	local tier = tierById(tierId)
	if not tier then
		return nil
	end
	if not finite(tier.width) or not finite(tier.z0) or not finite(tier.z1) or not finite(tier.floor)
		or tier.width <= 10 or tier.z1 <= tier.z0 then
		return nil
	end
	local nodes = nodesFolder()
	local others = {}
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
		local spot = Vector3.new(x, tier.floor + 2, z)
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
	local shownLeft = left
	if type(shownLeft) ~= "number" or shownLeft ~= shownLeft or shownLeft == math.huge or shownLeft == -math.huge then
		shownLeft = 0
	end
	for _, player in ipairs(Players:GetPlayers()) do
		player:SetAttribute("Rush_Open", open)
		player:SetAttribute("Rush_Tier", tierId)
		player:SetAttribute("Rush_Name", text)
		player:SetAttribute("Rush_Left", math.max(0, math.floor(shownLeft)))
	end
end

local function publishCarry(player: Player, has: boolean)
	if typeof(player) ~= "Instance" then
		return
	end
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
			base * CFrame.new(x, y, -3.1) * CFrame.Angles(0, 0, ang), Color3.fromRGB(255, 196, 96), Enum.Material.Neon)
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
	local glow = part(m, "Rush glow", Vector3.new(3.2, 3.2, 3.2), base * CFrame.new(0, 2.6, -2.2), Color3.fromRGB(255, 200, 110),
		Enum.Material.Neon, { Shape = Enum.PartType.Ball, Transparency = 0.6 })
	local light = Instance.new("PointLight")
	light.Color = Color3.fromRGB(255, 200, 110)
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
		Color3.fromRGB(255, 196, 96), Enum.Material.Neon, { Transparency = 0.15 })
	local light = Instance.new("PointLight")
	light.Color = Color3.fromRGB(255, 196, 96)
	light.Range = 40
	light.Brightness = 1.15
	light.Parent = pillar
	part(holder, "Rush cap", Vector3.new(11, 11, 11), CFrame.new(base + Vector3.new(0, 340, 0)),
		Color3.fromRGB(224, 204, 164), Enum.Material.Glass)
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
	local ok = pcall(function()
		local Save = require(script.Parent:WaitForChild("Save"))
		local Mining = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Mining"))
		local kind = if tierId == "vault" then "tier2" elseif tierId == "dark" then "seam" else "tier1"
		local core = Mining.makeCore(kind, math.random(), math.random())
		table.insert(Save.profile(player).cores, core)
		Save.push(player)
		Save.toast(player, "Banked a " .. core.label)
		Save.save(player)
	end)
	return ok
end

local bankCore: (Player) -> ()

local function giveHeavyCore(player: Player, tierId: string)
	if typeof(player) ~= "Instance" then
		return
	end
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	local humanoid = ch and ch:FindFirstChildOfClass("Humanoid")
	if not root or not root:IsA("BasePart") or not humanoid then
		return
	end
	if carrier[player] then
		bankCore(player)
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
	-- Pass 19 round 8: a non-finite WalkSpeed must not turn the heavy-core slow into infinity.
	if type(base) ~= "number" or base ~= base or base == math.huge or base == -math.huge or base <= 0 then
		base = 18
	end
	local applied = base * SeamRush.SLOW
	carrier[player] = { part = part, speed = base, applied = applied, character = ch, tier = tierId }
	humanoid.WalkSpeed = applied
	publishCarry(player, true)
	print(string.format("[Rush] %s carries the heavy core, walk speed %.1f (was %.1f, -20%%)", player.Name,
		humanoid.WalkSpeed, base))
end

bankCore = function(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	local held = carrier[player]
	if not held then
		return
	end
	local ch = player.Character
	if held.character ~= ch or not held.part or not held.part.Parent then
		if held.part and held.part.Parent then
			held.part:Destroy()
		end
		carrier[player] = nil
		publishCarry(player, false)
		return
	end
	local humanoid = ch and ch:FindFirstChildOfClass("Humanoid")
	if held.part and held.part.Parent then
		held.part:Destroy()
	end
	if humanoid and math.abs(humanoid.WalkSpeed - held.applied) <= 0.05 then
		humanoid.WalkSpeed = held.speed
	end
	carrier[player] = nil
	publishCarry(player, false)
	CoreReward(player, held.tier)
	pcall(function()
		require(script.Parent:WaitForChild("GirlGear")).dropFromBank(player, held.tier)
	end)
	print(string.format("[Rush] %s banked the heavy core at the shop, walk speed %.1f (carry %.1f, base %.1f)",
		player.Name, if humanoid then humanoid.WalkSpeed else -1, held.applied, held.speed))
end

local function dropCarryPart(player: Player)
	local held = carrier[player]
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
	if typeof(player) ~= "Instance" then
		return
	end
	if not seam or typeof(seam) ~= "Instance" then
		return
	end
	if not seam:GetAttribute("Rush") or seam:GetAttribute("RushPaid") then
		return
	end
	seam:SetAttribute("RushPaid", true)
	local rawTier = seam:GetAttribute("SeamTier")
	local tierId = if type(rawTier) == "string" and SeamRush.NAMES[rawTier] then rawTier else "timber"
	local pay = SeamRush.PAY[tierId] or 30
	local _, total = pcall(function()
		local DeepWell = require(script.Parent:WaitForChild("DeepWell"))
		return DeepWell.addDust(player, pay)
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
end

function SeamRush.openNow(forcedTier: string?)
	if active then
		return nil
	end
	local tierId = forcedTier
	if type(tierId) ~= "string" or not SeamRush.NAMES[tierId] then
		tierId = nil
	end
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
	local spot = freeSpot(tierId)
	if not spot then
		print("[Rush] no clear spot to open in " .. tostring(tierId))
		return nil
	end
	local tier = tierById(tierId)
	local baseHits = 4
	if tier then
		baseHits = 4
	end
	local model = buildVein(tierId, spot)
	local hits = baseHits * 3
	model:SetAttribute("Cavern", true)
	model:SetAttribute("SeamTier", tierId)
	model:SetAttribute("Spent", false)
	model:SetAttribute("Kind", if tierId == "vault" then "tier2" else if tierId == "dark" then "seam" else "tier1")
	model:SetAttribute("MineStr", 0)
	model:SetAttribute("Stage", 0)
	model:SetAttribute("Hits", hits)
	model:SetAttribute("Pick", SeamRush.PICK[tierId] or 1)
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
function SeamRush.start(cavern)
	if started then
		return
	end
	started = true
	if type(cavern) == "table" and type(cavern.TIERS) == "table" then
		cavernTiers = cavern.TIERS
	end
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
						Transparency = if beam.Transparency > 0.2 then 0.1 else 0.32,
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
					if held.part and held.part.Parent then
						held.part:Destroy()
					end
					carrier[player] = nil
					publishCarry(player, false)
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
	local function payOf(key)
		local v = SeamRush.PAY[key]
		if type(v) == "number" and v == v and math.abs(v) ~= math.huge then
			return math.floor(v)
		end
		return 30
	end
	local payTimber, payDark, payVault = payOf("timber"), payOf("dark"), payOf("vault")
	print(string.format("[Rush] seam rush ready, opens every %d s for %d s, triple pay %d/%d/%d", SeamRush.PERIOD,
		SeamRush.OPEN, payTimber, payDark, payVault))
	print("[Rush] next opens in " .. tostring(SeamRush.PERIOD) .. " s")
end

return SeamRush
