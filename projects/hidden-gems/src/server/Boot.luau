--!strict
-- Server boot. All rewards, upgrades and saves are decided here.
-- The client only displays replicated player attributes.
-- This is a module so the cloud Luau inspector can require and boot the exact same world;
-- Main.server only starts it in a live server.

local Players = game:GetService("Players")
-- Explicit even if a Studio save changed the service property: a missing character is
-- indistinguishable from an empty game to a player.
Players.CharacterAutoLoads = true
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local DataStoreService = game:GetService("DataStoreService")
local InsertService = game:GetService("InsertService")
local Lighting = game:GetService("Lighting")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining"))
local Persistence = require(Shared:WaitForChild("Persistence"))
local PickaxeFactory = require(script.Parent:WaitForChild("Pickaxe"))
local PropAssets = require(Shared:WaitForChild("PropAssets"))
local Sfx = require(Shared:WaitForChild("Sfx"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))

local function new_sound(): Sound
	return Instance.new("Sound")
end
local TAPERED = Enum.RollOffMode.InverseTapered

local STORE_NAME = "HiddenGems_v1"
local SAVE_INTERVAL = 90
local DEPOSIT_HITS = 3
local RESPAWN_MIN = 5
local RESPAWN_MAX = 9

local store: any = nil
local rng = Random.new()

local storeAdapter = {
	get = function(key: string)
		if not store then
			error("DataStore unavailable")
		end
		return store:GetAsync(key)
	end,
	set = function(key: string, value: any)
		if not store then
			error("DataStore unavailable")
		end
		store:SetAsync(key, value)
	end,
}

type State = {
	gems: number,
	pickaxe: number,
	discovered: { [string]: boolean },
	equipped: string?,
	finds: number,
	lastMine: number,
	dirty: boolean,
	loadSucceeded: boolean,
}

type CavePropPlacement = {
	key: string,
	position: Vector3,
	yaw: number,
}

type Deposit = {
	core: Part,
	prompt: ProximityPrompt,
	light: PointLight,
	sparkles: ParticleEmitter,
	swing: Sound,
	impact: Sound,
	breakSound: Sound,
	active: boolean,
	hits: number,
	token: number,
	rarity: string,
	baseColor: Color3,
}

local states: { [Player]: State } = {}
local loading: { [Player]: boolean } = {}
local shopPrompt: ProximityPrompt? = nil
local deposits: { Deposit } = {}

-- ------------------------------------------------------------------- state
local function key_for(player: Player): string
	return "player_" .. tostring(player.UserId)
end

local function equipped_gem(state: State)
	if state.equipped then
		return Mining.by_id(state.equipped)
	end
	return nil
end

local function power_of(state: State): number
	local gem = equipped_gem(state)
	return Mining.mining_power(1, state.pickaxe, if gem then gem.power else 1)
end

local function load_state(player: Player): State
	local values = Persistence.load(key_for(player), storeAdapter, task.wait)
	if not values.loadSucceeded then
		warn(string.format("[server] not saving %s this session: the existing save could not be read", player.Name))
	end
	return {
		gems = values.gems,
		pickaxe = values.pickaxe,
		discovered = values.discovered,
		equipped = values.equipped,
		finds = 0,
		lastMine = 0,
		dirty = values.dirty,
		loadSucceeded = values.loadSucceeded,
	}
end

local function save_state(player: Player, state: State)
	local outcome = Persistence.save(key_for(player), state, storeAdapter)
	if outcome == "failed" then
		warn(string.format("[server] save failed for %s", player.Name))
	end
end

-- ------------------------------------------------------------------ player UI
local function publish(player: Player, state: State)
	local gem = equipped_gem(state)
	local power = power_of(state)

	local found: { string } = {}
	for _, rarity in Mining.rarities() do
		local candidate = Mining.gem(rarity)
		if state.discovered[candidate.id] then
			table.insert(found, candidate.id)
		end
	end

	player:SetAttribute("Gems", state.gems)
	player:SetAttribute("Pickaxe", state.pickaxe)
	player:SetAttribute("Power", power)
	player:SetAttribute("Collection", #found)
	player:SetAttribute("Equipped", if gem then gem.name else "None")
	player:SetAttribute("CollectionIds", table.concat(found, ","))

	local stats = player:FindFirstChild("leaderstats")
	if stats then
		local gems = stats:FindFirstChild("Gems")
		if gems and gems:IsA("IntValue") then
			gems.Value = state.gems
		end
		local powerStat = stats:FindFirstChild("Power")
		if powerStat and powerStat:IsA("NumberValue") then
			powerStat.Value = power
		end
	end

	if shopPrompt then
		shopPrompt.ObjectText = string.format("Pickaxe Lv %d — %d gems", state.pickaxe, Mining.pickaxe_cost(state.pickaxe))
	end
end

local function announce(player: Player, state: State, message: string, gemId: string?, first: boolean?)
	state.finds += 1
	-- One packed attribute, so the card never reads a gem id from before this event.
	local event = string.format(
		"%d|%s|%s|%s",
		state.finds,
		gemId or "",
		if first == true then "1" else "0",
		message
	)
	player:SetAttribute("LastFindEvent", event)
end

-- ------------------------------------------------------------------- deposits
local function paint_deposit(deposit: Deposit, rarity: string)
	local gem = Mining.gem(rarity)
	local color = Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])

	deposit.rarity = rarity
	deposit.baseColor = color
	deposit.core.Color = color
	deposit.core.Material = Enum.Material.Glass
	deposit.core.Transparency = 0
	deposit.core.Size = Vector3.new(2.6, 4.6, 2.6)
	deposit.prompt.ObjectText = gem.name .. " vein"
	deposit.prompt.Enabled = true
	deposit.light.Color = color
	deposit.light.Enabled = true
	deposit.sparkles.Color = ColorSequence.new(color)
	deposit.sparkles.Enabled = true
	deposit.active = true
	deposit.hits = DEPOSIT_HITS
end

local function respawn(deposit: Deposit)
	paint_deposit(deposit, Mining.roll_rarity(rng:NextNumber()))
end

local function deplete(deposit: Deposit)
	deposit.active = false
	deposit.breakSound:Play()
	deposit.token += 1
	local token = deposit.token
	deposit.prompt.Enabled = false
	deposit.light.Enabled = false
	deposit.sparkles.Enabled = false
	deposit.core.Transparency = 0.85
	task.delay(RESPAWN_MIN + rng:NextNumber() * (RESPAWN_MAX - RESPAWN_MIN), function()
		if deposit.token == token then
			respawn(deposit)
		end
	end)
end

local function flash(deposit: Deposit)
	deposit.core.Color = Color3.new(1, 1, 1)
	task.delay(0.08, function()
		if deposit.active then
			deposit.core.Color = deposit.baseColor
		end
	end)
end

local function mine_deposit(player: Player, deposit: Deposit)
	local state = states[player]
	if not state or not deposit.active then
		return
	end
	if os.clock() - state.lastMine < 0.35 then
		return
	end
	state.lastMine = os.clock()

	local gem = Mining.gem(deposit.rarity)
	local first = not state.discovered[gem.id]
	if first then
		state.discovered[gem.id] = true
		Persistence.equip_best(state)
	end

	local award = Mining.reward(gem, power_of(state))
	state.gems += award
	state.dirty = true
	publish(player, state)

	local message = string.format("+%d gems · %s vein", award, gem.name)
	if first then
		message = string.format("First discovery: %s! +%d gems", gem.name, award)
	end
	announce(player, state, message, gem.id, first)

	deposit.swing:Play()
	deposit.impact:Play()
	flash(deposit)
	deposit.hits -= 1
	if deposit.hits <= 0 then
		deplete(deposit)
	end
end

local function try_mine(player: Player)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return
	end
	local nearest: Deposit? = nil
	local best = 14
	for _, deposit in deposits do
		if deposit.active then
			local distance = (root.Position - deposit.core.Position).Magnitude
			if distance <= best then
				nearest = deposit
				best = distance
			end
		end
	end
	if nearest then
		mine_deposit(player, nearest)
	end
end

-- ---------------------------------------------------------------- miner NPC
-- Mica is an original, script-built miner. She is deliberately server-owned so every
-- player sees the same walk and the same vein strikes. She does not award loot yet; she is
-- the visible "someone is actually mining" character that the empty edit view was missing.
local function npc_strike(deposit: Deposit)
	if not deposit.active then
		return
	end
	local gem = Mining.gem(deposit.rarity)
	deposit.swing:Play()
	flash(deposit)
	deposit.hits -= 1
	print(string.format("[Mica] strikes the %s vein (%d hits left)", gem.name, deposit.hits))
	if deposit.hits <= 0 then
		deplete(deposit)
	end
end

local function miner_part(
	name: string,
	size: Vector3,
	position: Vector3,
	color: Color3,
	parent: Instance
): Part
	local part = Instance.new("Part")
	part.Name = name
	part.Size = size
	part.Position = position
	part.Color = color
	part.Material = Enum.Material.SmoothPlastic
	part.Anchored = false
	part.CanCollide = false
	part.Massless = true
	part.TopSurface = Enum.SurfaceType.Smooth
	part.BottomSurface = Enum.SurfaceType.Smooth
	part.Parent = parent
	return part
end

local function weld_to(part: BasePart, anchor: BasePart): WeldConstraint
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = anchor
	weld.Part1 = part
	weld.Parent = anchor
	return weld
end

local function build_miner(parent: Instance): (Model, Humanoid, Motor6D)
	local model = Instance.new("Model")
	model.Name = "MicaTheMiner"

	local mint = Color3.fromRGB(122, 220, 190)
	local cloth = Color3.fromRGB(29, 54, 56)
	local skin = Color3.fromRGB(236, 202, 178)
	local wood = Color3.fromRGB(91, 65, 42)

	local root = miner_part("HumanoidRootPart", Vector3.new(2, 2, 1), Vector3.new(7, 3, 8), mint, model)
	root.Transparency = 1
	root.CanCollide = false
	root.Massless = false
	-- The world is driven in headless Luau Execution too, where player physics is not
	-- simulated. An anchored root moved by a server tween keeps the NPC visibly travelling
	-- on both a live server and the inspector; Humanoid still marks her as a character rig.
	root.Anchored = true

	local torso = miner_part("Torso", Vector3.new(2, 2, 1), Vector3.new(7, 3, 8), cloth, model)
	local head = miner_part("Head", Vector3.new(1.8, 1.5, 1.6), Vector3.new(7, 4.7, 8), skin, model)
	local leftArm = miner_part("Left Arm", Vector3.new(1, 2, 1), Vector3.new(5.5, 3.1, 8), cloth, model)
	local rightArm = miner_part("Right Arm", Vector3.new(1, 2, 1), Vector3.new(8.5, 3.1, 8), cloth, model)
	local leftLeg = miner_part("Left Leg", Vector3.new(1, 2, 1), Vector3.new(6.5, 1, 8), cloth, model)
	local rightLeg = miner_part("Right Leg", Vector3.new(1, 2, 1), Vector3.new(7.5, 1, 8), cloth, model)

	local hair = miner_part("HairShard", Vector3.new(1.3, 1.7, 0.7), Vector3.new(7, 5.65, 8), mint, model)
	hair.Material = Enum.Material.Glass
	hair.CFrame = hair.CFrame * CFrame.Angles(0, math.rad(45), math.rad(45))

	weld_to(torso, root)
	weld_to(head, root)
	weld_to(leftArm, root)

	-- Hips are motors rather than welds so the walker has visible leg swing while the
	-- server tween carries the anchored rig between veins.
	local leftHip = Instance.new("Motor6D")
	leftHip.Name = "Left Hip"
	leftHip.Part0 = torso
	leftHip.Part1 = leftLeg
	leftHip.C0 = CFrame.new(-0.5, -2, 0)
	leftHip.C1 = CFrame.new(0, 0, 0)
	leftHip.Parent = torso

	local rightHip = Instance.new("Motor6D")
	rightHip.Name = "Right Hip"
	rightHip.Part0 = torso
	rightHip.Part1 = rightLeg
	rightHip.C0 = CFrame.new(0.5, -2, 0)
	rightHip.C1 = CFrame.new(0, 0, 0)
	rightHip.Parent = torso

	-- The right shoulder stays a Motor6D so the pickaxe can swing during a strike.
	local rightShoulder = Instance.new("Motor6D")
	rightShoulder.Name = "Right Shoulder"
	rightShoulder.Part0 = torso
	rightShoulder.Part1 = rightArm
	rightShoulder.C0 = CFrame.new(1.5, 0.2, 0)
	rightShoulder.C1 = CFrame.new(0, 0.2, 0)
	rightShoulder.Parent = torso

	local handle = miner_part("PickaxeHandle", Vector3.new(0.22, 2.2, 0.22), Vector3.new(9.2, 2.6, 8), wood, model)
	local pickHead = miner_part("PickaxeHead", Vector3.new(1.8, 0.35, 0.35), Vector3.new(9.9, 3.5, 8), mint, model)
	pickHead.Material = Enum.Material.Neon
	weld_to(handle, rightArm)
	weld_to(pickHead, handle)

	local humanoid = Instance.new("Humanoid")
	humanoid.Name = "Humanoid"
	humanoid.RigType = Enum.HumanoidRigType.R6
	humanoid.WalkSpeed = 5
	humanoid.HipHeight = 0
	humanoid.Parent = model

	model.PrimaryPart = root
	model.Parent = parent

	local billboard = Instance.new("BillboardGui")
	billboard.Name = "MinerTag"
	billboard.Size = UDim2.fromOffset(210, 54)
	billboard.StudsOffset = Vector3.new(0, 2.3, 0)
	billboard.AlwaysOnTop = true
	billboard.MaxDistance = 90
	billboard.Parent = head

	local nameLabel = Instance.new("TextLabel")
	nameLabel.BackgroundTransparency = 1
	nameLabel.Size = UDim2.fromScale(1, 0.58)
	nameLabel.Font = Enum.Font.GothamBold
	nameLabel.Text = "MICA · MINER"
	nameLabel.TextColor3 = mint
	nameLabel.TextScaled = true
	nameLabel.Parent = billboard

	local subLabel = Instance.new("TextLabel")
	subLabel.BackgroundTransparency = 1
	subLabel.Position = UDim2.fromScale(0, 0.58)
	subLabel.Size = UDim2.fromScale(1, 0.35)
	subLabel.Font = Enum.Font.GothamMedium
	subLabel.Text = "she walks the seams and mines them"
	subLabel.TextColor3 = Color3.fromRGB(205, 225, 232)
	subLabel.TextScaled = true
	subLabel.Parent = billboard

	return model, humanoid, rightShoulder
end

local function start_miner(parent: Instance)
	local model, humanoid, shoulder = build_miner(parent)
	local root = model.PrimaryPart
	if not root then
		warn("[server] Mica has no primary part; skipping her walk")
		return
	end
	local restC0 = shoulder.C0
	local swingC0 = restC0 * CFrame.Angles(math.rad(-72), 0, 0)
	local leftHip = model:FindFirstChild("Left Hip") :: Motor6D?
	local rightHip = model:FindFirstChild("Right Hip") :: Motor6D?
	local leftHipRest = leftHip and leftHip.C0
	local rightHipRest = rightHip and rightHip.C0
	local route = {
		-- Start with a real move, not the spawn point: a zero-length MoveTo made
		-- the first four seconds look like a broken walker in the inspector.
		Vector3.new(4, 3, 6),
		Vector3.new(-4, 3, 7),
		Vector3.new(-7, 3, 10),
		Vector3.new(7, 3, 8),
	}

	task.spawn(function()
		local phase = 0
		while model.Parent do
			local delta = task.wait()
			phase += delta * 7
			if leftHip and rightHip and leftHipRest and rightHipRest then
				leftHip.C0 = leftHipRest * CFrame.Angles(math.rad(math.sin(phase) * 24), 0, 0)
				rightHip.C0 = rightHipRest * CFrame.Angles(math.rad(-math.sin(phase) * 24), 0, 0)
			end
		end
	end)

	task.spawn(function()
		local index = 1
		while model.Parent and humanoid.Parent and humanoid.Health > 0 do
			local target = route[index]
			local distance = (target - root.Position).Magnitude
			local tween = TweenService:Create(
				root,
				TweenInfo.new(math.max(0.8, distance / 5), Enum.EasingStyle.Linear),
				{ CFrame = CFrame.new(target) }
			)
			tween:Play()
			tween.Completed:Wait()

			local nearest: Deposit? = nil
			local best = 8
			for _, deposit in deposits do
				if deposit.active then
					local gap = (root.Position - deposit.core.Position).Magnitude
					if gap <= best then
						nearest = deposit
						best = gap
					end
				end
			end

			if nearest then
				for swing = 1, 3 do
					if not model.Parent then
						break
					end
					TweenService:Create(shoulder, TweenInfo.new(0.16), { C0 = swingC0 }):Play()
					task.wait(0.2)
					npc_strike(nearest)
					TweenService:Create(shoulder, TweenInfo.new(0.22), { C0 = restC0 }):Play()
					task.wait(swing == 3 and 1.2 or 0.5)
				end
			end

			index = index % #route + 1
		end
	end)
end

local function make_part(size: Vector3, position: Vector3, color: Color3, material: Enum.Material, parent: Instance): Part
	local part = Instance.new("Part")
	part.Size = size
	part.Position = position
	part.Color = color
	part.Material = material
	part.Anchored = true
	part.TopSurface = Enum.SurfaceType.Smooth
	part.BottomSurface = Enum.SurfaceType.Smooth
	part.Parent = parent
	return part
end

-- Decorative CC0 props. They are intentionally non-collidable and have no prompts: the
-- mineable veins remain the only interactable objects in the cave.
local CAVE_PROP_LAYOUT: { CavePropPlacement } = {
	{ key = "StoneLarge", position = Vector3.new(-13, 0, -35), yaw = 0.3 },
	{ key = "StoneLarge", position = Vector3.new(13, 0, -36), yaw = -0.6 },
	{ key = "StoneLarge", position = Vector3.new(-26, 0, -17), yaw = 1.1 },
	{ key = "StoneLarge", position = Vector3.new(27, 0, -14), yaw = -0.2 },
	{ key = "StoneSmall", position = Vector3.new(9, 0, -32), yaw = 0.8 },
	{ key = "StoneSmall", position = Vector3.new(-20, 0, -30), yaw = -1.3 },
	{ key = "IronNugget", position = Vector3.new(-8, 0, -34), yaw = 0.4 },
	{ key = "CopperNugget", position = Vector3.new(8, 0, -28), yaw = -0.7 },
	{ key = "GoldNugget", position = Vector3.new(11, 0, -22), yaw = 1.2 },
}

local function build_cave_props(parent: Instance): Folder
	local folder = Instance.new("Folder")
	folder.Name = "CaveProps"
	folder.Parent = parent

	-- Load each unique model once, then clone it for every placement. LoadAsset is a
	-- server-only API and the assets belong to the experience owner.
	local templates: { [string]: Model } = {}
	for _, spec in PropAssets.specs do
		local ok, loaded = pcall(function()
			return InsertService:LoadAsset(spec.assetId)
		end)
		if ok and loaded and loaded:IsA("Model") and loaded:FindFirstChildWhichIsA("BasePart", true) then
			templates[spec.key] = loaded
		else
			warn(string.format("[server] cave prop %s (%d) did not load: %s", spec.displayName, spec.assetId, tostring(loaded)))
		end
	end

	for index, placement in CAVE_PROP_LAYOUT do
		local spec = PropAssets.by_id(placement.key)
		local template = spec and templates[spec.key]
		if spec and template then
			local model = template:Clone()
			model.Name = string.format("CaveProp_%s_%02d", spec.key, index)
			model:SetAttribute("KayKitAssetId", spec.assetId)
			model:SetAttribute("Licence", "CC0-1.0")

			for _, item in model:GetDescendants() do
				if item:IsA("BasePart") then
					item.Anchored = true
					item.CanCollide = false
					item.CanQuery = false
					item.CanTouch = false
				elseif item:IsA("ProximityPrompt") then
					item:Destroy()
				end
			end

			local primary = model.PrimaryPart or model:FindFirstChildWhichIsA("BasePart", true)
			if primary then
				model.PrimaryPart = primary
			end

			local extent = model:GetExtentsSize()
			local longest = math.max(extent.X, extent.Y, extent.Z)
			if longest > 0 then
				local scaled = pcall(function()
					model:ScaleTo(spec.targetSize / longest)
				end)
				if not scaled then
					warn("[server] cave prop " .. model.Name .. " could not scale")
				end
			end

			model:PivotTo(CFrame.new(placement.position) * CFrame.Angles(0, placement.yaw, 0))
			local bounds, boundsSize = model:GetBoundingBox()
			local bottom = bounds.Y - boundsSize.Y / 2
			model:PivotTo(bounds + Vector3.new(0, placement.position.Y - bottom, 0))
			model.Parent = folder
		elseif not spec then
			warn(string.format("[server] cave prop layout key %q is not registered", placement.key))
		end
	end

	for _, template in templates do
		template:Destroy()
	end
	return folder
end

local function make_deposit(position: Vector3, parent: Instance): Deposit
	local model = Instance.new("Model")
	model.Name = "CrystalVein"
	model.Parent = parent

	local core = make_part(
		Vector3.new(2.6, 4.6, 2.6),
		position + Vector3.new(0, 2.3, 0),
		Color3.fromRGB(122, 220, 190),
		Enum.Material.Glass,
		model
	)
	core.Name = "Core"
	core.CanCollide = false

	local rock = make_part(
		Vector3.new(5.2, 1.1, 5.2),
		position + Vector3.new(0, 0.4, 0),
		Color3.fromRGB(70, 74, 88),
		Enum.Material.Slate,
		model
	)
	rock.Name = "Base"
	rock.CanCollide = true

	local shardLeft = make_part(
		Vector3.new(1.1, 2.4, 1.1),
		position + Vector3.new(-2.1, 1.6, 0.4),
		Color3.fromRGB(180, 200, 210),
		Enum.Material.Glass,
		model
	)
	shardLeft.CanCollide = false
	shardLeft.CFrame = shardLeft.CFrame * CFrame.Angles(0, 0, math.rad(18))

	local shardRight = make_part(
		Vector3.new(1.0, 2.0, 1.0),
		position + Vector3.new(2.0, 1.3, -0.5),
		Color3.fromRGB(180, 200, 210),
		Enum.Material.Glass,
		model
	)
	shardRight.CanCollide = false
	shardRight.CFrame = shardRight.CFrame * CFrame.Angles(0, 0, math.rad(-22))

	local light = Instance.new("PointLight")
	light.Range = 16
	light.Brightness = 1.4
	light.Color = core.Color
	light.Parent = core

	local sparkles = Instance.new("ParticleEmitter")
	sparkles.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	sparkles.Rate = 7
	sparkles.Lifetime = NumberRange.new(0.4, 1.0)
	sparkles.Speed = NumberRange.new(0.4, 1.4)
	sparkles.Size = NumberSequence.new(0.3)
	sparkles.LightEmission = 1
	sparkles.Color = ColorSequence.new(core.Color)
	sparkles.Parent = core

	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Mine"
	prompt.ObjectText = "Crystal vein"
	prompt.HoldDuration = 0.65
	prompt.MaxActivationDistance = 12
	prompt.RequiresLineOfSight = false
	prompt.Parent = core

	local swing = Sfx.make(SoundAssets, core, "PickaxeSwing", new_sound, TAPERED)
	local impact = Sfx.make(SoundAssets, core, "PickaxeImpact", new_sound, TAPERED)
	local breakSound = Sfx.make(SoundAssets, core, "VeinBreak", new_sound, TAPERED)

	local deposit: Deposit = {
		core = core,
		prompt = prompt,
		light = light,
		sparkles = sparkles,
		swing = swing,
		impact = impact,
		breakSound = breakSound,
		active = true,
		hits = DEPOSIT_HITS,
		token = 0,
		rarity = "Common",
		baseColor = core.Color,
	}
	paint_deposit(deposit, Mining.roll_rarity(rng:NextNumber()))

	prompt.Triggered:Connect(function(player)
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if not root or not root:IsA("BasePart") then
			return
		end
		if (root.Position - core.Position).Magnitude > 14 then
			return
		end
		mine_deposit(player, deposit)
	end)

	return deposit
end

-- ----------------------------------------------------------------------- shop
local function build_shop(parent: Instance, position: Vector3)
	local model = Instance.new("Model")
	model.Name = "PickaxePad"
	model.Parent = parent

	local pad = make_part(Vector3.new(9, 0.7, 9), position, Color3.fromRGB(28, 40, 56), Enum.Material.Metal, model)
	pad.Name = "Pad"
	pad.CanCollide = true

	local ring = make_part(Vector3.new(9.4, 0.15, 9.4), position + Vector3.new(0, 0.41, 0), Color3.fromRGB(70, 220, 255), Enum.Material.Neon, model)
	ring.Name = "Ring"
	ring.CanCollide = false

	local marker = make_part(Vector3.new(0.8, 3.2, 0.8), position + Vector3.new(0, 2.2, 0), Color3.fromRGB(255, 214, 110), Enum.Material.Neon, model)
	marker.Name = "Marker"
	marker.CanCollide = false

	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Upgrade"
	prompt.ObjectText = "Pickaxe"
	prompt.HoldDuration = 0.4
	prompt.MaxActivationDistance = 14
	prompt.RequiresLineOfSight = false
	prompt.Parent = pad
	shopPrompt = prompt
	local purchase = Sfx.make(SoundAssets, pad, "PadPurchase", new_sound, TAPERED)

	prompt.Triggered:Connect(function(player)
		local state = states[player]
		if not state or not player.Character then
			return
		end
		local root = player.Character:FindFirstChild("HumanoidRootPart")
		if not root or not root:IsA("BasePart") or (root.Position - pad.Position).Magnitude > 16 then
			return
		end
		local cost = Mining.pickaxe_cost(state.pickaxe)
		if state.gems < cost then
			announce(player, state, string.format("Need %d more gems for the next pickaxe", cost - state.gems))
			return
		end
		state.gems -= cost
		state.pickaxe += 1
		state.dirty = true
		publish(player, state)
		purchase:Play()
		announce(player, state, string.format("Pickaxe Lv %d — power %.2fx", state.pickaxe, power_of(state)))
		pad.Color = Color3.new(1, 1, 1)
		task.delay(0.1, function()
			pad.Color = Color3.fromRGB(28, 40, 56)
		end)
	end)
end

-- ---------------------------------------------------------------------- world
local function build_world()
	local old = workspace:FindFirstChild("HiddenGemsWorld")
	if old then
		old:Destroy()
	end
	local world = Instance.new("Folder")
	world.Name = "HiddenGemsWorld"
	world.Parent = workspace

	-- The floor and spawn are static Workspace children, so a script failure can never leave
	-- the server with no ground and no character. Keep them out of HiddenGemsWorld: that
	-- folder is destroyed at the top of a rebuild, and safety geometry must survive it.
	local fallbackFloor = workspace:FindFirstChild("FallbackFloor")
	if fallbackFloor and fallbackFloor:IsA("Part") then
		fallbackFloor.Anchored = true
		fallbackFloor.CanCollide = true
		fallbackFloor.Color = Color3.fromRGB(56, 98, 74)
		fallbackFloor.Material = Enum.Material.Grass
	else
		local ground = make_part(
			Vector3.new(260, 2, 260),
			Vector3.new(0, -1, 0),
			Color3.fromRGB(56, 98, 74),
			Enum.Material.Grass,
			workspace
		)
		ground.Name = "FallbackFloor"
	end

	local fallbackSpawn = workspace:FindFirstChild("FallbackSpawn")
	if fallbackSpawn and fallbackSpawn:IsA("SpawnLocation") then
		fallbackSpawn.Anchored = true
		fallbackSpawn.CanCollide = true
		fallbackSpawn.Enabled = true
		fallbackSpawn.Neutral = true
		fallbackSpawn.Duration = 0
		fallbackSpawn.Color = Color3.fromRGB(70, 90, 120)
		fallbackSpawn.Material = Enum.Material.Slate
	else
		local spawn = Instance.new("SpawnLocation")
		spawn.Size = Vector3.new(18, 1, 18)
		spawn.Position = Vector3.new(0, 0.5, 18)
		spawn.Anchored = true
		spawn.Neutral = true
		spawn.Duration = 0
		spawn.Color = Color3.fromRGB(70, 90, 120)
		spawn.Material = Enum.Material.Slate
		spawn.TopSurface = Enum.SurfaceType.Smooth
		spawn.Name = "FallbackSpawn"
		spawn.Parent = workspace
	end

	-- Path tiles and spawn pylons match the edit-view StaticMap. They are visual only.
	for _, z in ipairs({ 14, 10, 6 }) do
		local path = make_part(
			Vector3.new(4, 0.2, 4),
			Vector3.new(0, 0.1, z),
			Color3.fromRGB(107, 97, 82),
			Enum.Material.Slate,
			world
		)
		path.Name = "Path"
	end
	for _, x in ipairs({ -7, 7 }) do
		local pylon = make_part(
			Vector3.new(1, 4, 1),
			Vector3.new(x, 2, 18),
			Color3.fromRGB(70, 220, 255),
			Enum.Material.Neon,
			world
		)
		pylon.Name = "SpawnPylon"
		pylon.CanCollide = false
	end

	-- Mine mouth and rails: the same shapes are in the edit-view StaticMap.
	for _, x in ipairs({ -7, 7 }) do
		local pillar = make_part(
			Vector3.new(6, 12, 6),
			Vector3.new(x, 6, -42),
			Color3.fromRGB(41, 36, 33),
			Enum.Material.Rock,
			world
		)
		pillar.Name = "MinePillar"
	end
	local lintel = make_part(
		Vector3.new(20, 3, 6),
		Vector3.new(0, 12.5, -42),
		Color3.fromRGB(51, 43, 38),
		Enum.Material.Rock,
		world
	)
	lintel.Name = "MineLintel"
	local opening = make_part(
		Vector3.new(12, 10, 1),
		Vector3.new(0, 5, -39.2),
		Color3.fromRGB(8, 10, 15),
		Enum.Material.Rock,
		world
	)
	opening.Name = "MineOpening"
	opening.CanCollide = false
	for _, x in ipairs({ -2, 2 }) do
		local rail = make_part(
			Vector3.new(0.4, 0.2, 54),
			Vector3.new(x, 0.2, -9),
			Color3.fromRGB(89, 97, 107),
			Enum.Material.Metal,
			world
		)
		rail.Name = "MineRail"
		rail.CanCollide = false
	end
	for index = 1, 9 do
		local tie = make_part(
			Vector3.new(4.8, 0.2, 0.8),
			Vector3.new(0, 0.16, 16 - (index - 1) * 6),
			Color3.fromRGB(77, 54, 31),
			Enum.Material.Wood,
			world
		)
		tie.Name = "RailTie"
		tie.CanCollide = false
	end

	local ringPositions = {
		Vector3.new(-27, 0, -8),
		Vector3.new(-16, 0, -26),
		Vector3.new(0, 0, -32),
		Vector3.new(17, 0, -25),
		Vector3.new(28, 0, -7),
		Vector3.new(4, 0, 4),
	}
	for _, position in ringPositions do
		table.insert(deposits, make_deposit(position, world))
	end

	build_shop(world, Vector3.new(22, 0, 20))
	start_miner(world)

	-- Low rocks around the rim: silhouette, no gameplay.
	for i = 1, 10 do
		local angle = (i / 10) * math.pi * 2
		local radius = 46 + (i % 3) * 5
		local rock = make_part(
			Vector3.new(6 + i % 3, 4 + i % 4, 6),
			Vector3.new(math.cos(angle) * radius, 1.5, math.sin(angle) * radius),
			Color3.fromRGB(52, 58, 70),
			Enum.Material.Rock,
			world
		)
		rock.CFrame = rock.CFrame * CFrame.Angles(0, angle, 0.12)
	end

	build_cave_props(world)

	local signPart = make_part(Vector3.new(1, 1, 1), Vector3.new(0, 10, 10), Color3.new(1, 1, 1), Enum.Material.SmoothPlastic, world)
	signPart.Transparency = 1
	signPart.CanCollide = false

	local billboard = Instance.new("BillboardGui")
	billboard.Name = "Title"
	billboard.Size = UDim2.fromScale(34, 10)
	billboard.StudsOffset = Vector3.new(0, 4, 0)
	billboard.AlwaysOnTop = true
	billboard.MaxDistance = 140
	billboard.Parent = signPart

	local title = Instance.new("TextLabel")
	title.Size = UDim2.fromScale(1, 0.62)
	title.BackgroundTransparency = 1
	title.Font = Enum.Font.GothamBold
	title.Text = "HIDDEN GEMS"
	title.TextColor3 = Color3.fromRGB(255, 214, 110)
	title.TextScaled = true
	title.Parent = billboard

	local subtitle = Instance.new("TextLabel")
	subtitle.Position = UDim2.fromScale(0, 0.62)
	subtitle.Size = UDim2.fromScale(1, 0.3)
	subtitle.BackgroundTransparency = 1
	subtitle.Font = Enum.Font.Gotham
	subtitle.Text = "mine the veins · grow your pickaxe · find the four"
	subtitle.TextColor3 = Color3.fromRGB(210, 235, 245)
	subtitle.TextScaled = true
	subtitle.Parent = billboard

	Lighting.ClockTime = 14.25
	Lighting.Brightness = 2
	Lighting.Ambient = Color3.fromRGB(74, 82, 100)
	Lighting.OutdoorAmbient = Color3.fromRGB(96, 104, 122)
	Lighting.FogEnd = 420
	Lighting.FogColor = Color3.fromRGB(150, 185, 200)

	if not Lighting:FindFirstChildOfClass("Atmosphere") then
		local atmosphere = Instance.new("Atmosphere")
		atmosphere.Density = 0.32
		atmosphere.Haze = 1.2
		atmosphere.Color = Color3.fromRGB(190, 220, 235)
		atmosphere.Decay = Color3.fromRGB(104, 120, 150)
		atmosphere.Parent = Lighting
	end
	if not Lighting:FindFirstChildOfClass("BloomEffect") then
		local bloom = Instance.new("BloomEffect")
		bloom.Intensity = 0.35
		bloom.Size = 24
		bloom.Parent = Lighting
	end
end

-- --------------------------------------------------------------------- join
local function give_pickaxe(player: Player)
	local backpack = player:FindFirstChildOfClass("Backpack")
	if not backpack then
		return
	end
	if backpack:FindFirstChild("Pickaxe") then
		return
	end

	local tool = PickaxeFactory.new()
	tool.Parent = backpack
	tool.Activated:Connect(function()
		try_mine(player)
	end)
end

local function setup_player(player: Player)
	if states[player] or loading[player] then
		return
	end
	loading[player] = true
	local state = load_state(player)
	if player.Parent == nil then
		loading[player] = nil
		return
	end
	states[player] = state
	loading[player] = nil

	local stats = Instance.new("Folder")
	stats.Name = "leaderstats"
	stats.Parent = player

	local gems = Instance.new("IntValue")
	gems.Name = "Gems"
	gems.Value = state.gems
	gems.Parent = stats

	local power = Instance.new("NumberValue")
	power.Name = "Power"
	power.Value = power_of(state)
	power.Parent = stats

	publish(player, state)
	announce(player, state, "Mine a glowing vein to find your first gem")

	local function apply_character(character: Model)
		local humanoid = character:WaitForChild("Humanoid")
		if humanoid and humanoid:IsA("Humanoid") then
			humanoid.WalkSpeed = 20
			humanoid.JumpPower = 55
		end
		task.defer(function()
			local backpack = player:WaitForChild("Backpack", 5)
			if not backpack then
				return
			end
			give_pickaxe(player)
			local tool = backpack:FindFirstChild("Pickaxe")
			if tool and humanoid and humanoid:IsA("Humanoid") then
				humanoid:EquipTool(tool)
			end
		end)
	end
	player.CharacterAdded:Connect(apply_character)
	if player.Character then
		apply_character(player.Character)
	end

	-- CharacterAutoLoads is explicitly on, but a player who connects during a slow server
	-- start can still arrive without a body. A delayed, guarded LoadCharacter is the last
	-- safety net; it never duplicates a character that already exists.
	task.delay(2, function()
		if player.Parent and not player.Character then
			local ok, err = pcall(function()
				player:LoadCharacter()
			end)
			if not ok then
				warn("[server] could not load character for " .. player.Name .. ": " .. tostring(err))
			end
		end
	end)
end

local function autosave()
	for player, state in pairs(states) do
		save_state(player, state)
	end
	task.delay(SAVE_INTERVAL, autosave)
end

local worldOk, worldErr = pcall(build_world)
if not worldOk then
	-- The static floor, spawn and edit-view map stay in Workspace, so players still land
	-- somewhere and the place does not become a void.
	warn("[server] world build failed: " .. tostring(worldErr))
else
	-- The interactive world is complete. Remove the edit-view preview so the two maps do not
	-- overlap in a live server. If the build failed, the preview deliberately stays.
	local staticMap = workspace:FindFirstChild("StaticMap")
	if staticMap then
		staticMap:Destroy()
	end
end

-- Open the store only after the world exists. If DataStore is unavailable, the map and
-- character still load and the session runs read-only instead of losing the whole place.
local storeOk, storeErr = pcall(function()
	store = DataStoreService:GetDataStore(STORE_NAME)
end)
if not storeOk then
	warn("[server] DataStore unavailable; progress will not be saved: " .. tostring(storeErr))
end

Players.PlayerAdded:Connect(setup_player)
for _, player in Players:GetPlayers() do
	setup_player(player)
end

Players.PlayerRemoving:Connect(function(player)
	loading[player] = nil
	local state = states[player]
	if state then
		save_state(player, state)
		states[player] = nil
	end
end)

-- A Luau Execution task has no live job. Skipping BindToClose there keeps the headless
-- boot report about the world, not a callback that only applies to a real server.
if game.JobId ~= "" then
	game:BindToClose(function()
		for player, state in pairs(states) do
			save_state(player, state)
		end
		task.wait(1)
	end)
end

-- A headless Luau task has no live job and must not leave a scheduled save loop behind.
if game.JobId ~= "" then
	task.delay(SAVE_INTERVAL, autosave)
end
print("[server] Hidden Gems ready: six veins, one pickaxe pad, four original gems")

return {}
