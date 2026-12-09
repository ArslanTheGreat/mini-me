--!strict
-- Server-built ambient wildlife. Every creature is a small anchored primitive model;
-- the server owns its orbit and pulse cue, so clients cannot spawn or teleport fauna.
-- This is intentionally cosmetic: no rewards, collisions or mining state depend on it.

local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Layout = require(Shared:WaitForChild("ArchipelagoLayout"))
local Sfx = require(Shared:WaitForChild("Sfx"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))
local WildlifeData = require(Shared:WaitForChild("Wildlife"))

local TAPERED = Enum.RollOffMode.InverseTapered

type State = {
	species: WildlifeData.Species,
	model: Model,
	root: BasePart,
	index: number,
	cueAt: number,
	sound: any,
}

export type Context = {
	notify: ((player: Player, message: string) -> ())?,
}

local folder: Folder? = nil
local states: { State } = {}
local connection: RBXScriptConnection? = nil
local context: Context? = nil

local function new_sound(): Sound
	return Instance.new("Sound")
end

local function part(
	model: Model,
	name: string,
	size: Vector3,
	position: Vector3,
	color: Color3,
	material: Enum.Material
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.Position = position
	item.Color = color
	item.Material = material
	item.Anchored = true
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = model
	return item
end

local function build_walker(species: WildlifeData.Species, model: Model, color: Color3, accent: Color3): BasePart
	local scale = species.size
	local body = part(model, "Body", Vector3.new(scale * 0.8, scale * 0.62, scale * 1.45), Vector3.zero, color, Enum.Material.SmoothPlastic)
	body.Shape = Enum.PartType.Ball
	part(model, "Head", Vector3.new(scale * 0.48, scale * 0.46, scale * 0.55), Vector3.new(0, scale * 0.42, scale * 0.82), accent, Enum.Material.SmoothPlastic)
	for _, x in { -1, 1 } do
		part(
			model,
			"Eye",
			Vector3.new(scale * 0.09, scale * 0.09, scale * 0.07),
			Vector3.new(x * scale * 0.17, scale * 0.48, scale * 1.08),
			Color3.fromRGB(22, 28, 34),
			Enum.Material.Neon
		)
	end
	if species.id == "pine_stag" then
		for _, x in { -1, 1 } do
			local antler = part(
				model,
				"Antler",
				Vector3.new(scale * 0.07, scale * 0.62, scale * 0.07),
				Vector3.new(x * scale * 0.3, scale * 0.8, scale * 0.78),
				accent,
				Enum.Material.SmoothPlastic
			)
			antler.CFrame = antler.CFrame * CFrame.Angles(0, 0, math.rad(x * -22))
		end
	elseif species.id == "meadow_hopper" then
		for _, x in { -1, 1 } do
			local ear = part(
				model,
				"Ear",
				Vector3.new(scale * 0.1, scale * 0.55, scale * 0.1),
				Vector3.new(x * scale * 0.18, scale * 0.95, scale * 0.8),
				accent,
				Enum.Material.SmoothPlastic
			)
			ear.CFrame = ear.CFrame * CFrame.Angles(math.rad(x * -8), 0, 0)
		end
	elseif species.id == "emberling" then
		local glow = part(model, "EmberCore", Vector3.new(scale * 0.38, scale * 0.22, scale * 0.38), Vector3.new(0, scale * 0.35, 0), accent, Enum.Material.Neon)
		local light = Instance.new("PointLight")
		light.Range = scale * 8
		light.Brightness = 0.9
		light.Color = accent
		light.Parent = glow
	end
	for _, x in { -1, 1 } do
		for _, z in { -0.42, 0.42 } do
			part(
				model,
				"Leg",
				Vector3.new(scale * 0.16, scale * 0.7, scale * 0.16),
				Vector3.new(x * scale * 0.27, -scale * 0.52, z * scale),
				color,
				Enum.Material.SmoothPlastic
			)
		end
	end
	part(model, "Tail", Vector3.new(scale * 0.2, scale * 0.2, scale * 0.55), Vector3.new(0, scale * 0.18, -scale * 0.86), accent, Enum.Material.SmoothPlastic)
	return body
end

local function build_swimmer(species: WildlifeData.Species, model: Model, color: Color3, accent: Color3): BasePart
	local scale = species.size
	local body = part(model, "Body", Vector3.new(scale * 1.2, scale * 0.34, scale * 1.55), Vector3.zero, color, Enum.Material.SmoothPlastic)
	body.Shape = Enum.PartType.Ball
	part(model, "TailFin", Vector3.new(scale * 0.9, scale * 0.08, scale * 0.65), Vector3.new(0, 0, -scale * 1.02), accent, Enum.Material.Neon)
	for _, x in { -1, 1 } do
		part(model, "Eye", Vector3.new(scale * 0.08, scale * 0.08, scale * 0.06), Vector3.new(x * scale * 0.3, scale * 0.08, scale * 0.68), Color3.fromRGB(16, 24, 30), Enum.Material.Neon)
	end
	for _, x in { -1, 1 } do
		local fin = part(model, "Fin", Vector3.new(scale * 0.75, scale * 0.07, scale * 0.32), Vector3.new(x * scale * 0.62, 0, -scale * 0.16), accent, Enum.Material.SmoothPlastic)
		fin.CFrame = fin.CFrame * CFrame.Angles(0, 0, math.rad(x * 18))
	end
	return body
end

local function build_flyer(species: WildlifeData.Species, model: Model, color: Color3, accent: Color3): BasePart
	local scale = species.size
	local body = part(model, "Body", Vector3.new(scale * 1.05, scale * 0.34, scale * 1.7), Vector3.zero, color, Enum.Material.SmoothPlastic)
	body.Shape = Enum.PartType.Ball
	for _, x in { -1, 1 } do
		local wing = part(
			model,
			"Wing",
			Vector3.new(scale * 1.75, scale * 0.07, scale * 0.7),
			Vector3.new(x * scale * 1.08, 0, -scale * 0.06),
			accent,
			Enum.Material.Neon
		)
		wing.CFrame = wing.CFrame * CFrame.Angles(0, math.rad(x * 16), math.rad(x * -9))
	end
	part(model, "Tail", Vector3.new(scale * 0.18, scale * 0.16, scale * 0.7), Vector3.new(0, 0, -scale * 0.94), accent, Enum.Material.SmoothPlastic)
	for _, x in { -1, 1 } do
		part(model, "Eye", Vector3.new(scale * 0.08, scale * 0.08, scale * 0.06), Vector3.new(x * scale * 0.32, scale * 0.06, scale * 0.68), Color3.fromRGB(20, 24, 28), Enum.Material.Neon)
	end
	return body
end

local function placed(species: WildlifeData.Species, point: WildlifeData.Point): Vector3
	local mapped = Layout.place(species.biome, point)
	-- The sky rays used to circle the small Y 82 islands. Keep them above the new Y 330
	-- island's grass instead of at its surface.
	local lift = if species.biome == "Skyreach" then 18 else 0
	return Vector3.new(mapped.x, mapped.y + lift, mapped.z)
end

local function build_one(species: WildlifeData.Species, index: number): State?
	local model = Instance.new("Model")
	model.Name = string.format("%s_%02d", species.name, index)
	model:SetAttribute("Wildlife", true)
	model:SetAttribute("SpeciesId", species.id)
	model:SetAttribute("Biome", species.biome)

	local color = Color3.fromRGB(species.color[1], species.color[2], species.color[3])
	local accent = Color3.fromRGB(species.accent[1], species.accent[2], species.accent[3])
	local body = if species.kind == "walker"
		then build_walker(species, model, color, accent)
		elseif species.kind == "swimmer"
		then build_swimmer(species, model, color, accent)
		else
			build_flyer(species, model, color, accent)
	model.PrimaryPart = body
	model.Parent = folder

	local start = placed(species, WildlifeData.orbit(species, index, 0))
	local baseY = start.y + (if species.kind == "walker" then species.size * 0.88 else 0)
	model:PivotTo(CFrame.new(start.x, baseY, start.z))

	local ok, sound = pcall(Sfx.make, SoundAssets, body, species.cue, new_sound, TAPERED)
	if ok and sound then
		-- WaterLap is also a looping ambience cue. A creature call is a one-shot, so it
		-- must explicitly clear the loop flag before the timed Play calls below.
		sound.Looped = false
	else
		-- A missing cue must not take the whole world down; the creature remains visible.
		warn(string.format("[wildlife] cue %s unavailable: %s", species.cue, tostring(sound)))
		sound = nil
	end

	local state: State = {
		species = species,
		model = model,
		root = body,
		index = index,
		cueAt = os.clock() + species.cueInterval * (0.35 + index / species.count),
		sound = sound,
	}
	-- A scan is a cosmetic interaction: it plays the creature call and shows a toast.
	-- The server owns the prompt, so a client cannot spawn or move the creature.
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "ScanPrompt"
	prompt.ActionText = "Scan"
	prompt.ObjectText = species.name
	prompt.HoldDuration = 0.35
	prompt.MaxActivationDistance = 10
	prompt.RequiresLineOfSight = false
	prompt.Parent = body
	prompt.Triggered:Connect(function(player)
		local scans = player:GetAttribute("Scans")
		player:SetAttribute("Scans", (if type(scans) == "number" then scans else 0) + 1)
		if context and context.notify then
			context.notify(player, string.format("Scanned the %s · +5 field notes", species.name))
		end
		if state.sound then
			state.sound:Play()
		end
	end)
	return state
end

local function update(): ()
	for _, state in states do
		local species = state.species
		local elapsed = os.clock()
		local point = placed(species, WildlifeData.orbit(species, state.index, elapsed))
		local baseY = point.y + (if species.kind == "walker" then species.size * 0.88 else 0)
		local position = Vector3.new(point.x, baseY, point.z)
		local angle = species.phase + elapsed * species.speed / species.radius
		local tangent = Vector3.new(-math.sin(angle), 0, math.cos(angle))
		-- The primitive models put their head on local +Z. CFrame.lookAt aims its local
		-- -Z at the target, so aim at the point behind the creature to face it forward.
		local look = position - tangent
		local cf = CFrame.lookAt(position, look)
		if species.kind == "flyer" then
			cf = cf * CFrame.Angles(0, 0, math.sin(elapsed * 1.7 + species.phase) * math.rad(12))
		end
		state.model:PivotTo(cf)

		if state.sound and elapsed >= state.cueAt then
			state.sound:Play()
			state.cueAt = elapsed + species.cueInterval
		end
	end
end

local Wildlife = {}

function Wildlife.build(parent: Instance): Folder
	local built = Instance.new("Folder")
	built.Name = "Wildlife"
	built.Parent = parent
	built:SetAttribute("SpeciesCount", #WildlifeData.list())
	folder = built
	states = {}
	for _, species in WildlifeData.list() do
		for index = 1, species.count do
			local state = build_one(species, index)
			if state then
				table.insert(states, state)
			end
		end
	end
	built:SetAttribute("CreatureCount", #states)
	return built
end

function Wildlife.start(ctx: Context?): ()
	context = ctx
	if connection then
		return
	end
	connection = RunService.Heartbeat:Connect(update)
end

function Wildlife.stop(): ()
	if connection then
		connection:Disconnect()
		connection = nil
	end
end

return Wildlife
