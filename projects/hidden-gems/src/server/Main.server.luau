--!strict
-- Server entry point. All rewards, upgrades and saves are decided here.
-- The client only displays replicated player attributes.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local DataStoreService = game:GetService("DataStoreService")
local Lighting = game:GetService("Lighting")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining"))
local SaveRules = require(Shared:WaitForChild("SaveRules"))

local STORE_NAME = "HiddenGems_v1"
local SAVE_INTERVAL = 90
local DEPOSIT_HITS = 3
local RESPAWN_MIN = 5
local RESPAWN_MAX = 9

local store = DataStoreService:GetDataStore(STORE_NAME)
local rng = Random.new()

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

type Deposit = {
	core: Part,
	prompt: ProximityPrompt,
	light: PointLight,
	sparkles: ParticleEmitter,
	active: boolean,
	hits: number,
	token: number,
	rarity: string,
	baseColor: Color3,
}

local states: { [Player]: State } = {}
local loading: { [Player]: boolean } = {}
local shopPrompt: ProximityPrompt? = nil

-- ------------------------------------------------------------------- state
local function key_for(player: Player): string
	return "player_" .. tostring(player.UserId)
end

local function default_state(): State
	return {
		gems = 0,
		pickaxe = 1,
		discovered = {},
		equipped = nil,
		finds = 0,
		lastMine = 0,
		dirty = false,
		-- Never save a state whose real save could not be read: that would overwrite it.
		loadSucceeded = false,
	}
end

local function collection_size(state: State): number
	local count = 0
	for _ in state.discovered do
		count += 1
	end
	return count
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

local function equip_best(state: State)
	local best = equipped_gem(state)
	for id in state.discovered do
		local candidate = Mining.by_id(id)
		if candidate and Mining.stronger(candidate, best) then
			best = candidate
			state.equipped = candidate.id
		end
	end
	if best then
		state.equipped = best.id
	end
end

local function load_state(player: Player): State
	local state = default_state()
	local ok, result = false, nil
	for attempt = 1, 2 do
		ok, result = pcall(function()
			return store:GetAsync(key_for(player))
		end)
		if ok then
			break
		end
		warn(string.format("[server] save load failed for %s (attempt %d/2): %s", player.Name, attempt, tostring(result)))
		if attempt < 2 then
			task.wait(1)
		end
	end
	if not ok then
		-- Keep the session playable, but refuse every save so the unreadable save is not replaced.
		warn(string.format("[server] not saving %s this session: the existing save could not be read", player.Name))
		return state
	end
	state.loadSucceeded = true
	if type(result) ~= "table" then
		return state
	end

	local data = result :: { [string]: any }
	if type(data.gems) == "number" and data.gems > 0 then
		state.gems = math.floor(data.gems)
	end
	if type(data.pickaxe) == "number" then
		state.pickaxe = math.clamp(math.floor(data.pickaxe), 1, 50)
	end
	if type(data.discovered) == "table" then
		for id, found in pairs(data.discovered) do
			if type(id) == "string" and found == true and Mining.by_id(id) then
				state.discovered[id] = true
			end
		end
	end
	if type(data.equipped) == "string" and state.discovered[data.equipped] and Mining.by_id(data.equipped) then
		state.equipped = data.equipped
	end
	equip_best(state)
	return state
end

local function save_state(player: Player, state: State)
	if SaveRules.decide(state.dirty, state.loadSucceeded) ~= "save" then
		return
	end
	local ok, err = pcall(function()
		store:SetAsync(key_for(player), {
			gems = state.gems,
			pickaxe = state.pickaxe,
			discovered = state.discovered,
			equipped = state.equipped,
		})
	end)
	if ok then
		state.dirty = false
	else
		warn(string.format("[server] save failed for %s: %s", player.Name, tostring(err)))
	end
end

-- ------------------------------------------------------------------ player UI
local function publish(player: Player, state: State)
	local gem = equipped_gem(state)
	local power = power_of(state)

	player:SetAttribute("Gems", state.gems)
	player:SetAttribute("Pickaxe", state.pickaxe)
	player:SetAttribute("Power", power)
	player:SetAttribute("Collection", collection_size(state))
	player:SetAttribute("Equipped", if gem then gem.name else "None")

	local found: { string } = {}
	for _, rarity in Mining.rarities() do
		local candidate = Mining.gem(rarity)
		if state.discovered[candidate.id] then
			table.insert(found, candidate.id)
		end
	end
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
	player:SetAttribute("LastFindId", gemId or "")
	player:SetAttribute("LastFindFirst", first == true)
	player:SetAttribute("LastFind", message)
	player:SetAttribute("LastFindSeq", state.finds)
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
		equip_best(state)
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

	flash(deposit)
	deposit.hits -= 1
	if deposit.hits <= 0 then
		deplete(deposit)
	end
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

	local deposit: Deposit = {
		core = core,
		prompt = prompt,
		light = light,
		sparkles = sparkles,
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

	local ground = make_part(
		Vector3.new(260, 2, 260),
		Vector3.new(0, -1, 0),
		Color3.fromRGB(56, 98, 74),
		Enum.Material.Grass,
		world
	)
	ground.Name = "Ground"

	local spawn = Instance.new("SpawnLocation")
	spawn.Size = Vector3.new(18, 1, 18)
	spawn.Position = Vector3.new(0, 1.5, 18)
	spawn.Anchored = true
	spawn.Neutral = true
	spawn.Duration = 0
	spawn.Color = Color3.fromRGB(70, 90, 120)
	spawn.Material = Enum.Material.Slate
	spawn.TopSurface = Enum.SurfaceType.Smooth
	spawn.Parent = world

	local ringPositions = {
		Vector3.new(-27, 0, -8),
		Vector3.new(-16, 0, -26),
		Vector3.new(0, 0, -32),
		Vector3.new(17, 0, -25),
		Vector3.new(28, 0, -7),
		Vector3.new(4, 0, 4),
	}
	for _, position in ringPositions do
		make_deposit(position, world)
	end

	build_shop(world, Vector3.new(22, 0, 20))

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
local function setup_player(player: Player)
	if states[player] or loading[player] then
		return
	end
	loading[player] = true
	local state = load_state(player)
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
	end
	player.CharacterAdded:Connect(apply_character)
	if player.Character then
		apply_character(player.Character)
	end
end

local function autosave()
	for player, state in pairs(states) do
		save_state(player, state)
	end
	task.delay(SAVE_INTERVAL, autosave)
end

build_world()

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

game:BindToClose(function()
	for player, state in pairs(states) do
		save_state(player, state)
	end
	task.wait(1)
end)

task.delay(SAVE_INTERVAL, autosave)
print("[server] Hidden Gems ready: six veins, one pickaxe pad, four original gems")
