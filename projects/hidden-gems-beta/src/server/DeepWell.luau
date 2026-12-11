--!nonstrict
-- ServerScriptService/BetaServer/DeepWell
-- The Deep Well summon: portal, Gem Dust, server-authoritative rolls, pity, collection, and two
-- girls built from parts. Everything that matters happens here, on the server. The client only
-- draws what this module sends it.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local DataStoreService = game:GetService("DataStoreService")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local DeepWell = {}

DeepWell.PORTAL = Vector3.new(4240, 0, 800)
DeepWell.COST = 50
DeepWell.BULK_COST = 450
DeepWell.DUST_PER_SEAM = 10
DeepWell.DUPLICATE_REFUND = 25
DeepWell.RANKS = { "C", "B", "A", "S", "SS" }
DeepWell.RATES = { C = 60, B = 28, A = 9, S = 2.5, SS = 0.5 }
DeepWell.GIRLS = {
	{
		id = "miner",
		name = "MICA",
		role = "MINER",
		line = "Works the seams. Every seam you break gives one more Gem Dust.",
		accent = Color3.fromRGB(255, 190, 96),
	},
	{
		id = "fighter",
		name = "RIYA",
		role = "FIGHTER",
		line = "Guards the Deep Well. Her weapon stays holstered until the fight pass.",
		accent = Color3.fromRGB(120, 200, 255),
	},
}

local STORE = "HiddenGemsBetaSummon1"
local profiles = {}
local store = nil

local function blank()
	return { dust = 0, pityA = 0, pityS = 0, pulls = 0, collection = {}, bonus = 0 }
end

local function keyOf(player: Player): string
	return "dw_" .. tostring(player.UserId)
end

local function saveProfile(player: Player)
	local p = profiles[player]
	if not p then return end
	local data = {
		dust = p.dust,
		pityA = p.pityA,
		pityS = p.pityS,
		pulls = p.pulls,
		collection = p.collection,
	}
	if store then
		pcall(function()
			store:SetAsync(keyOf(player), data)
		end)
	end
end

local function push(player: Player)
	local p = profiles[player]
	if not p then return end
	local before = p.lastDust or 0
	p.lastDust = p.dust
	player:SetAttribute("DW_Dust", p.dust)
	player:SetAttribute("DW_PityA", p.pityA)
	player:SetAttribute("DW_PityS", p.pityS)
	player:SetAttribute("DW_Pulls", p.pulls)
	local parts = {}
	for _, girl in ipairs(DeepWell.GIRLS) do
		table.insert(parts, girl.id .. ":" .. tostring(p.collection[girl.id] or 0))
	end
	player:SetAttribute("DW_Collection", table.concat(parts, ","))
	-- the first time the balance covers a pull, the well calls out
	if before < DeepWell.COST and p.dust >= DeepWell.COST and DeepWell.onReady then
		DeepWell.onReady(player, p.dust)
	end
end

function DeepWell.state(player: Player)
	local p = profiles[player]
	if not p then
		return { dust = 0, cost = DeepWell.COST, pityA = 0, pityS = 0, pulls = 0, collection = {} }
	end
	return {
		dust = p.dust,
		cost = DeepWell.COST,
		pityA = p.pityA,
		pityS = p.pityS,
		pulls = p.pulls,
		collection = p.collection,
	}
end

function DeepWell.addDust(player: Player, amount: number)
	local p = profiles[player]
	if not p then return 0 end
	-- the Miner girl is the small mining bonus: one more dust on every seam
	if (p.collection["miner"] or 0) > 0 then
		amount += 1
	end
	p.dust += amount
	push(player)
	saveProfile(player)
	return p.dust
end

local function rollRank(rng: Random): string
	local roll = rng:NextNumber(0, 100)
	local run = 0
	for _, rank in ipairs(DeepWell.RANKS) do
		run += DeepWell.RATES[rank]
		if roll <= run then
			return rank
		end
	end
	return "C"
end

local function rankAtLeast(rank: string, floorLetter: string): boolean
	local order = { C = 1, B = 2, A = 3, S = 4, SS = 5 }
	return order[rank] >= order[floorLetter]
end

-- One server roll. Costs nothing; the callers charge for it. Pity is applied here.
local function rollOnce(player: Player)
	local p = profiles[player]
	local pityBefore = { A = p.pityA, S = p.pityS }
	p.pulls += 1
	p.pityA += 1
	p.pityS += 1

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

	local girl = DeepWell.GIRLS[rng:NextInteger(1, #DeepWell.GIRLS)]
	local owned = p.collection[girl.id] or 0
	local duplicate = owned > 0
	p.collection[girl.id] = owned + 1
	if duplicate then
		p.dust += DeepWell.DUPLICATE_REFUND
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

-- Server-authoritative single pull. Returns the whole result, pity before and after included.
function DeepWell.pull(player: Player)
	local p = profiles[player]
	if not p then
		return { ok = false, reason = "no profile" }
	end
	if p.dust < DeepWell.COST then
		return { ok = false, reason = "not enough gem dust", dust = p.dust, cost = DeepWell.COST }
	end
	p.dust -= DeepWell.COST
	local r = rollOnce(player)
	push(player)
	saveProfile(player)
	r.ok = true
	r.dust = p.dust
	return r
end

-- Ten pulls for 450: ten for the price of nine. Same rolls, same pity, same refunds.
function DeepWell.pullMany(player: Player, count: number)
	local p = profiles[player]
	if not p then
		return { ok = false, reason = "no profile" }
	end
	local cost = DeepWell.BULK_COST
	if count ~= 10 then
		return { ok = false, reason = "bulk size is ten" }
	end
	if p.dust < cost then
		return { ok = false, reason = "not enough gem dust", dust = p.dust, cost = cost }
	end
	p.dust -= cost
	local results = {}
	for i = 1, count do
		table.insert(results, rollOnce(player))
	end
	push(player)
	saveProfile(player)
	return { ok = true, bulk = true, results = results, dust = p.dust, cost = cost, pityAfter = { A = p.pityA, S = p.pityS } }
end

-- ---------------------------------------------------------------- the portal
local function part(parent: Instance, name: string, size: Vector3, cf: CFrame, color: Color3, material: Enum.Material, extra: { [string]: any }?)
	local p = Instance.new("Part")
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
	return p
end

local function buildPortal(): Model
	local old = workspace:FindFirstChild("DeepWellPortal")
	if old then old:Destroy() end
	local model = Instance.new("Model")
	model.Name = "DeepWellPortal"

	local centre = DeepWell.PORTAL
	local stone = Color3.fromRGB(150, 146, 138)
	local deep = Color3.fromRGB(70, 60, 96)

	-- a standing stone ring: sixteen cut blocks on a 7.2 stud circle
	for i = 0, 15 do
		local a = (i / 16) * math.pi * 2
		local cf = CFrame.new(centre + Vector3.new(math.cos(a) * 7.2, 7.6 + math.sin(a) * 7.2, 0))
			* CFrame.Angles(0, 0, a + math.pi / 2)
		part(model, "Ring stone", Vector3.new(3.6, 2.6, 2.2), cf, stone, Enum.Material.Limestone)
	end
	-- two feet and a step so the ring reads as built, not floating
	for _, side in ipairs({ -1, 1 }) do
		part(model, "Ring foot", Vector3.new(4.4, 2.4, 4.4), CFrame.new(centre + Vector3.new(side * 7.2, 1.2, 0)), stone, Enum.Material.Limestone)
	end
	part(model, "Portal step", Vector3.new(18, 0.8, 9), CFrame.new(centre + Vector3.new(0, 0.4, 0)), Color3.fromRGB(180, 174, 164), Enum.Material.Cobblestone)

	-- the glowing surface
	local face = part(model, "Portal face", Vector3.new(13, 13, 0.5), CFrame.new(centre + Vector3.new(0, 7.6, 0)), deep, Enum.Material.Glass, { Transparency = 0.35 })
	local faceLight = Instance.new("PointLight")
	faceLight.Name = "PortalGlow"
	faceLight.Color = Color3.fromRGB(150, 110, 255)
	faceLight.Range = 30
	faceLight.Brightness = 2.4
	faceLight.Parent = face

	-- a beam that can be seen from the street
	local beam = part(model, "Portal beam", Vector3.new(80, 9, 9), CFrame.new(centre + Vector3.new(0, 40, 0)) * CFrame.Angles(0, 0, math.rad(90)), Color3.fromRGB(160, 120, 255), Enum.Material.Neon, { Transparency = 0.86, CanCollide = false })
	local beamLight = Instance.new("PointLight")
	beamLight.Color = Color3.fromRGB(160, 120, 255)
	beamLight.Range = 40
	beamLight.Brightness = 1.6
	beamLight.Parent = beam

	-- sign
	part(model, "Sign post", Vector3.new(0.6, 10, 0.6), CFrame.new(centre + Vector3.new(0, 5, -3.4)), Color3.fromRGB(90, 64, 44), Enum.Material.Wood)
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
	signLight.Brightness = 1.2
	signLight.Color = Color3.fromRGB(255, 214, 150)
	signLight.Parent = board

	-- rune stones on the step
	for i = 1, 4 do
		local a = (i / 4) * math.pi * 2 + 0.4
		part(model, "Rune", Vector3.new(1.2, 1.2, 1.2), CFrame.new(centre + Vector3.new(math.cos(a) * 8.6, 0.9, math.sin(a) * 4.2)), Color3.fromRGB(130, 220, 255), Enum.Material.Neon)
	end

	local rim = Instance.new("Highlight")
	rim.Name = "Rim"
	rim.FillTransparency = 1
	rim.OutlineColor = Color3.fromRGB(180, 150, 255)
	rim.OutlineTransparency = 0.05
	rim.Parent = model

	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "Summon"
	prompt.ActionText = "Summon"
	prompt.ObjectText = "DEEP WELL"
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 14
	prompt.RequiresLineOfSight = false
	prompt.Parent = model:FindFirstChild("Portal step")

	model.Parent = workspace
	-- slow colour movement, so the surface never looks like a still image
	task.spawn(function()
		local a = Color3.fromRGB(130, 90, 240)
		local b = Color3.fromRGB(90, 210, 220)
		local t = 0
		while model.Parent do
			t += 1 / 30
			local k = (math.sin(t * 0.9) + 1) / 2
			face.Color = a:Lerp(b, k)
			faceLight.Color = a:Lerp(b, k)
			beam.Color = a:Lerp(b, 1 - k)
			task.wait(1 / 30)
		end
	end)
	return model
end

-- ---------------------------------------------------------------- the girls
local function limb(model: Model, name: string, size: Vector3, cf: CFrame, color: Color3, material: Enum.Material)
	local p = part(model, name, size, cf, color, material, { CanCollide = false })
	return p
end

local function faceGui(head: Part, accent: Color3)
	local gui = Instance.new("SurfaceGui")
	gui.Face = Enum.NormalId.Front
	gui.CanvasSize = Vector2.new(100, 100)
	gui.Parent = head
	local function eye(x: number)
		local e = Instance.new("Frame")
		e.BackgroundColor3 = Color3.fromRGB(40, 30, 30)
		e.BorderSizePixel = 0
		e.Position = UDim2.fromScale(x, 0.38)
		e.Size = UDim2.fromScale(0.1, 0.13)
		e.Parent = gui
		local c = Instance.new("UICorner")
		c.CornerRadius = UDim.new(1, 0)
		c.Parent = e
	end
	eye(0.3)
	eye(0.6)
	local mouth = Instance.new("Frame")
	mouth.BackgroundColor3 = accent
	mouth.BorderSizePixel = 0
	mouth.Position = UDim2.fromScale(0.4, 0.64)
	mouth.Size = UDim2.fromScale(0.2, 0.05)
	mouth.Parent = gui
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(1, 0)
	c.Parent = mouth
end

local function buildGirl(girl): Model
	local model = Instance.new("Model")
	model.Name = "Girl_" .. girl.id

	local skin = Color3.fromRGB(232, 196, 168)
	local hairColor = if girl.id == "miner" then Color3.fromRGB(96, 60, 36) else Color3.fromRGB(38, 32, 40)
	local shirt = if girl.id == "miner" then Color3.fromRGB(220, 150, 70) else Color3.fromRGB(70, 90, 130)
	local trousers = if girl.id == "miner" then Color3.fromRGB(70, 78, 96) else Color3.fromRGB(48, 52, 66)

	local root = part(model, "HumanoidRootPart", Vector3.new(2, 2, 1), CFrame.new(), Color3.new(0, 0, 1), Enum.Material.SmoothPlastic, { Transparency = 1, CanCollide = false })
	model.PrimaryPart = root

	-- legs and boots
	for _, side in ipairs({ -1, 1 }) do
		local tag = if side < 0 then "Left" else "Right"
		limb(model, tag .. "Leg", Vector3.new(1, 2, 1), CFrame.new(0.55 * side, -1.6, 0), trousers, Enum.Material.Fabric)
		limb(model, tag .. "Boot", Vector3.new(1.05, 0.6, 1.35), CFrame.new(0.55 * side, -2.7, 0.15), Color3.fromRGB(52, 40, 32), Enum.Material.Leather)
	end
	-- torso with a shirt, then overalls or a jacket over it
	limb(model, "Torso", Vector3.new(2, 2, 1), CFrame.new(0, 0, 0), shirt, Enum.Material.Fabric)
	if girl.id == "miner" then
		limb(model, "Overalls", Vector3.new(1.7, 1.5, 1.08), CFrame.new(0, -0.35, 0), Color3.fromRGB(60, 92, 140), Enum.Material.Fabric)
		limb(model, "Overall strap", Vector3.new(0.25, 1.1, 0.12), CFrame.new(-0.5, 0.6, -0.55), Color3.fromRGB(60, 92, 140), Enum.Material.Fabric)
		limb(model, "Overall strap", Vector3.new(0.25, 1.1, 0.12), CFrame.new(0.5, 0.6, -0.55), Color3.fromRGB(60, 92, 140), Enum.Material.Fabric)
	else
		limb(model, "Jacket", Vector3.new(2.15, 1.7, 1.12), CFrame.new(0, 0.15, 0), Color3.fromRGB(40, 52, 78), Enum.Material.Fabric)
		limb(model, "Collar", Vector3.new(1.5, 0.28, 1.15), CFrame.new(0, 1.05, 0), Color3.fromRGB(210, 216, 228), Enum.Material.Fabric)
	end
	-- arms and hands
	for _, side in ipairs({ -1, 1 }) do
		local tag = if side < 0 then "Left" else "Right"
		limb(model, tag .. "Arm", Vector3.new(1, 2, 1), CFrame.new(1.5 * side, 0, 0), shirt, Enum.Material.Fabric)
		limb(model, tag .. "Hand", Vector3.new(0.95, 0.75, 0.95), CFrame.new(1.5 * side, -1.25, 0), skin, Enum.Material.SmoothPlastic)
	end
	-- head and hair
	local head = limb(model, "Head", Vector3.new(1.9, 1.9, 1.9), CFrame.new(0, 2.1, 0), skin, Enum.Material.SmoothPlastic)
	head.Name = "Head"
	limb(model, "Hair", Vector3.new(2.0, 0.9, 2.0), CFrame.new(0, 3.05, 0.05), hairColor, Enum.Material.Fabric)
	limb(model, "Hair back", Vector3.new(1.9, 1.9, 0.5), CFrame.new(0, 2.3, 0.95), hairColor, Enum.Material.Fabric)
	limb(model, "Ponytail", Vector3.new(0.8, 1.6, 0.8), CFrame.new(0, 1.7, 1.15), hairColor, Enum.Material.Fabric)

	if girl.id == "miner" then
		limb(model, "Helmet", Vector3.new(2.1, 0.8, 2.1), CFrame.new(0, 3.3, 0.05), Color3.fromRGB(240, 196, 70), Enum.Material.SmoothPlastic)
		limb(model, "Helmet brim", Vector3.new(2.2, 0.2, 0.9), CFrame.new(0, 3.0, -1.2), Color3.fromRGB(240, 196, 70), Enum.Material.SmoothPlastic)
		local lamp = limb(model, "Helmet lamp", Vector3.new(0.6, 0.6, 0.4), CFrame.new(0, 3.35, -1.0), Color3.fromRGB(255, 246, 200), Enum.Material.Neon)
		local l = Instance.new("PointLight")
		l.Color = Color3.fromRGB(255, 236, 190)
		l.Range = 14
		l.Brightness = 1.2
		l.Parent = lamp
		-- pickaxe held at rest, worn on the back strap, not raised
		limb(model, "Pick handle", Vector3.new(0.22, 3.0, 0.22), CFrame.new(1.05, 0.2, 0.62) * CFrame.Angles(math.rad(18), 0, 0), Color3.fromRGB(150, 110, 70), Enum.Material.Wood)
		limb(model, "Pick head", Vector3.new(1.5, 0.35, 0.35), CFrame.new(1.05, 1.75, 0.95), Color3.fromRGB(140, 146, 152), Enum.Material.Metal)
	else
		for _, side in ipairs({ -1, 1 }) do
			limb(model, "Glove", Vector3.new(1.0, 0.8, 1.0), CFrame.new(1.5 * side, -1.25, 0), Color3.fromRGB(40, 44, 56), Enum.Material.Leather)
		end
		limb(model, "Glove cuff", Vector3.new(1.15, 0.35, 1.15), CFrame.new(-1.5, -0.8, 0), Color3.fromRGB(210, 216, 228), Enum.Material.Fabric)
		limb(model, "Glove cuff", Vector3.new(1.15, 0.35, 1.15), CFrame.new(1.5, -0.8, 0), Color3.fromRGB(210, 216, 228), Enum.Material.Fabric)
		limb(model, "Hair tie", Vector3.new(0.9, 0.25, 0.9), CFrame.new(0, 2.5, 1.05), girl.accent, Enum.Material.SmoothPlastic)
	end
	faceGui(head, girl.accent)

	model:SetAttribute("GirlId", girl.id)
	model:SetAttribute("GirlName", girl.name)
	model:SetAttribute("GirlLine", girl.line)
	model:SetAttribute("GirlRole", girl.role)
	return model
end

-- Idle breathing, a walk, and a cheer. Every part is anchored, so the pose is set outright.
local function animateGirl(model: Model)
	local base = {}
	for _, p in ipairs(model:GetChildren()) do
		if p:IsA("BasePart") then
			base[p] = model:GetPivot():ToObjectSpace(p.CFrame)
		end
	end
	local state = { cheerUntil = 0, walking = false }
	model:SetAttribute("CheerUntil", 0)

	local arms = { model:FindFirstChild("LeftArm"), model:FindFirstChild("RightArm") }
	local legs = { model:FindFirstChild("LeftLeg"), model:FindFirstChild("RightLeg") }
	local pivot = model:GetPivot()

	RunService.Heartbeat:Connect(function()
		if not model.Parent then return end
		local t = os.clock()
		pivot = model:GetPivot()
		local cheer = t < (model:GetAttribute("CheerUntil") or 0)
		local walk = model:GetAttribute("Walking") == true
		local breath = math.sin(t * 1.6) * 0.06
		for p, localCf in pairs(base) do
			if p.Parent == model then
				local cf = localCf
				if p.Name == "HumanoidRootPart" then
					cf = localCf * CFrame.new(0, breath + (cheer and math.abs(math.sin(t * 6)) * 0.5 or 0), 0)
				elseif p == arms[1] or p == arms[2] then
					local side = if p == arms[1] then 1 else -1
					local swing = 0
					if cheer then
						swing = math.rad(-150) - math.sin(t * 9 + side) * 0.25
					elseif walk then
						swing = math.sin(t * 6 + side * math.pi) * 0.5
					else
						swing = math.sin(t * 1.6) * 0.06
					end
					cf = localCf * CFrame.new(0, 1, 0) * CFrame.Angles(swing, 0, 0) * CFrame.new(0, -1, 0)
				elseif p == legs[1] or p == legs[2] then
					local side = if p == legs[1] then 1 else -1
					local swing = if walk then math.sin(t * 6 + side * math.pi) * 0.6 else 0
					cf = localCf * CFrame.new(0, 1, 0) * CFrame.Angles(swing, 0, 0) * CFrame.new(0, -1, 0)
				end
				p.CFrame = pivot * cf
			end
		end
	end)
	return state
end

DeepWell.girls = {}

local function spawnGirls()
	local old = workspace:FindFirstChild("DeepWellGirls")
	if old then old:Destroy() end
	local folder = Instance.new("Folder")
	folder.Name = "DeepWellGirls"
	folder.Parent = workspace
	local spots = { miner = Vector3.new(-9, 0, 7), fighter = Vector3.new(9, 0, 7) }
	for _, girl in ipairs(DeepWell.GIRLS) do
		local model = buildGirl(girl)
		local spot = DeepWell.PORTAL + spots[girl.id]
		model:PivotTo(CFrame.lookAt(spot, spot + Vector3.new(0, 0, 10)))
		model.Parent = folder
		model:SetAttribute("Home", spot)
		DeepWell.girls[girl.id] = model
		animateGirl(model)
	end
end

-- Turn to face the nearest player, and take a step in place if the pull happens.
local function facePlayers()
	task.spawn(function()
		while true do
			task.wait(0.25)
			for _, girl in ipairs(DeepWell.GIRLS) do
				local model = DeepWell.girls[girl.id]
				if model and model.Parent then
					local home: Vector3 = model:GetAttribute("Home")
					local nearest, best = nil, 34
					for _, player in ipairs(Players:GetPlayers()) do
						local ch = player.Character
						local root = ch and ch:FindFirstChild("HumanoidRootPart")
						if root then
							local d = (root.Position - home).Magnitude
							if d < best then
								nearest, best = root.Position, d
							end
						end
					end
					if nearest then
						model:PivotTo(CFrame.lookAt(home, Vector3.new(nearest.X, home.Y, nearest.Z)))
					else
						model:PivotTo(CFrame.lookAt(home, home + Vector3.new(0, 0, 10)))
					end
				end
			end
		end
	end)
end

-- A short, warm pulse on the portal so a player at 50 dust sees where to walk.
function DeepWell.pulse()
	local portal = workspace:FindFirstChild("DeepWellPortal")
	if not portal then return end
	local step = portal:FindFirstChild("Portal step")
	local face = step and step:FindFirstChild("Face")
	local ring = portal:FindFirstChild("Ring")
	local light = portal:FindFirstChild("Well light")
	local function bump(part, from, to)
		if part and part:IsA("BasePart") then
			part:SetAttribute("PulseFrom", from)
			part:SetAttribute("PulseTo", to)
		end
	end
	bump(face, 1, 1.6)
	if light and light:IsA("PointLight") then
		local was = light.Brightness
		light.Brightness = was + 2.5
		task.delay(1.4, function()
			if light.Parent then
				light.Brightness = was
			end
		end)
	end
	if ring and ring:IsA("BasePart") then
		local was = ring.Color
		ring.Color = Color3.fromRGB(255, 236, 200)
		task.delay(0.7, function()
			if ring.Parent then
				ring.Color = was
			end
		end)
	end
	print("[DeepWell] portal pulses for the pull price")
end

function DeepWell.cheer(girlId: string)
	local model = DeepWell.girls[girlId]
	if model then
		model:SetAttribute("CheerUntil", os.clock() + 3.5)
	end
end

-- ---------------------------------------------------------------- start
function DeepWell.start()
	pcall(function()
		store = DataStoreService:GetDataStore(STORE)
	end)

	local remotes = ReplicatedStorage:FindFirstChild("DeepWellRemotes")
	if remotes then remotes:Destroy() end
	remotes = Instance.new("Folder")
	remotes.Name = "DeepWellRemotes"
	remotes.Parent = ReplicatedStorage

	local getState = Instance.new("RemoteFunction")
	getState.Name = "GetState"
	getState.Parent = remotes
	local pull = Instance.new("RemoteFunction")
	pull.Name = "Pull"
	pull.Parent = remotes
	local open = Instance.new("RemoteEvent")
	open.Name = "Open"
	open.Parent = remotes
	local reveal = Instance.new("RemoteEvent")
	reveal.Name = "Reveal"
	reveal.Parent = remotes
	local ready = Instance.new("RemoteEvent")
	ready.Name = "Ready"
	ready.Parent = remotes
	DeepWell.onReady = function(player, dust)
		pcall(function()
			DeepWell.pulse()
			ready:FireClient(player, dust)
		end)
	end

	local portal = buildPortal()
	local prompt = portal:FindFirstChild("Portal step") and portal["Portal step"]:FindFirstChild("Summon")
	if prompt then
		(prompt :: ProximityPrompt).Triggered:Connect(function(player)
			open:FireClient(player, DeepWell.state(player))
		end)
	end

	getState.OnServerInvoke = function(player)
		return DeepWell.state(player)
	end

	pull.OnServerInvoke = function(player, count)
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

	local function load(player: Player)
		local data = nil
		if store then
			pcall(function()
				data = store:GetAsync(keyOf(player))
			end)
		end
		local p = blank()
		if type(data) == "table" then
			p.dust = tonumber(data.dust) or 0
			p.pityA = tonumber(data.pityA) or 0
			p.pityS = tonumber(data.pityS) or 0
			p.pulls = tonumber(data.pulls) or 0
			p.collection = type(data.collection) == "table" and data.collection or {}
		end
		profiles[player] = p
		push(player)
	end

	for _, player in ipairs(Players:GetPlayers()) do
		task.spawn(load, player)
	end
	Players.PlayerAdded:Connect(function(player)
		load(player)
		open:FireClient(player, DeepWell.state(player))
	end)
	Players.PlayerRemoving:Connect(function(player)
		saveProfile(player)
		profiles[player] = nil
	end)

	spawnGirls()
	facePlayers()
	-- periodic save, so a crash does not lose a pull
	task.spawn(function()
		while true do
			task.wait(60)
			for player in pairs(profiles) do
				saveProfile(player)
			end
		end
	end)
	print("[DeepWell] portal at", DeepWell.PORTAL, "girls", #DeepWell.GIRLS)
end

return DeepWell
