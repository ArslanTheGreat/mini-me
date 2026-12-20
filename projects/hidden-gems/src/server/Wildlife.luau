--!strict
-- Server-built ambient wildlife. Every creature is a small anchored primitive model;
-- the server owns its orbit and pulse cue, so clients cannot spawn or teleport fauna.
-- This is intentionally cosmetic: no rewards, collisions or mining state depend on it.

local Players = game:GetService("Players")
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
	-- Pass 58: the cue max distance, so a creature never calls into an unloaded or far zone.
	range: number,
	-- Travelled time, not wall clock: a pause slows this, so the creature idles in place
	-- without the orbit changing shape.
	progress: number,
	-- Wall clock at the last startle, and the direction it scurried.
	startleAt: number,
	startleX: number,
	startleZ: number,
	-- The cue's own speed multiplied by the per-creature drift.
	pitch: number,
	label: BillboardGui?,
}

export type Context = {
	notify: ((player: Player, message: string) -> ())?,
}

local folder: Folder? = nil
local states: { State } = {}
local connection: RBXScriptConnection? = nil
local removingConnection: RBXScriptConnection? = nil
local warnedCues: { [string]: boolean } = {}
local context: Context? = nil

local function new_sound(): Sound
	return Instance.new("Sound")
end

-- Pass 58: the cue carries its own audible range; a bad cue falls back to 80 studs.
local function cue_range(species): number
	local ok, cue = pcall(SoundAssets.cue, species.cue)
	local max = if ok and type(cue) == "table" then cue.maxDistance else nil
	if type(max) == "number" and max == max and max > 0 and max ~= math.huge then
		return max
	end
	return 80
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

local function make_label(root: BasePart, species: WildlifeData.Species, height: number): BillboardGui?
	local ok, built = pcall(function()
		local billboard = Instance.new("BillboardGui")
		billboard.Name = "ScanLabel"
		billboard.Size = UDim2.fromOffset(190, 22)
		billboard.StudsOffset = Vector3.new(0, height, 0)
		billboard.AlwaysOnTop = false
		billboard.MaxDistance = 34
		billboard.Enabled = false
		local text = Instance.new("TextLabel")
		text.Name = "Line"
		text.Size = UDim2.fromScale(1, 1)
		text.BackgroundTransparency = 1
		text.Font = Enum.Font.GothamBold
		text.Text = WildlifeData.scan_label(species)
		text.TextColor3 = Color3.fromRGB(238, 246, 250)
		text.TextStrokeColor3 = Color3.fromRGB(8, 12, 18)
		text.TextStrokeTransparency = 0.35
		text.TextSize = 11
		text.TextScaled = false
		text.Parent = billboard
		billboard.Parent = root
		return billboard
	end)
	if ok and built then
		return built
	end
	warn(string.format("[wildlife] label for %s unavailable: %s", species.id, tostring(built)))
	return nil
end

-- Pass 59: each listener hears a cue in their own PlayerGui folder only while that listener
-- is inside the cue range. One player cannot hear the other player's zone, and a respawn
-- never stacks a second folder or cue sound.
local WILDLIFE_AUDIO_FOLDER = "HiddenGemsWildlifeAudio"

local function listener_position(player): Vector3?
	if not player then
		return nil
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (root and root:IsA("BasePart")) then
		return nil
	end
	local p = root.Position
	if typeof(p) ~= "Vector3" then
		return nil
	end
	if p.X ~= p.X or p.Y ~= p.Y or p.Z ~= p.Z then
		return nil
	end
	if math.abs(p.X) == math.huge or math.abs(p.Y) == math.huge or math.abs(p.Z) == math.huge then
		return nil
	end
	return p
end

local function listener_folder(player): Folder?
	if not player then
		return nil
	end
	local gui = player:FindFirstChild("PlayerGui")
	if not (gui and gui:IsA("PlayerGui")) then
		return nil
	end
	local keep = nil
	for _, child in ipairs(gui:GetChildren()) do
		if child.Name == WILDLIFE_AUDIO_FOLDER and child:IsA("Folder") then
			if keep then child:Destroy() else keep = child end
		end
	end
	if not keep then
		keep = Instance.new("Folder")
		keep.Name = WILDLIFE_AUDIO_FOLDER
		keep.Parent = gui
	end
	return keep
end

local function cue_number(value, fallback)
	if type(value) == "number" then
		return value
	end
	return fallback
end

local function make_listener_router(species, cue, pitch, range): any
	local router = { active = {}, position = nil, range = range }
	local function sound_for(player)
		local existing = router.active[player]
		local folder = listener_folder(player)
		if not folder then
			return nil
		end
		local targetName = "WildlifeCue_" .. species.id
		local keep = nil
		for _, child in ipairs(folder:GetChildren()) do
			if child:IsA("Sound") and child.Name == targetName then
				if keep == nil then keep = child else child:Destroy() end
			end
		end
		if keep == nil then
			keep = new_sound()
			keep.Name = targetName
			keep.Looped = false
			keep.PlayOnRemove = false
			keep.Parent = folder
		elseif existing and existing ~= keep then
			existing:Destroy()
		end
		keep.SoundId = cue.id
		keep.PlaybackSpeed = cue_number(cue.speed, 1) * pitch
		router.active[player] = keep
		return keep
	end
	function router:Play()
		local position = self.position
		if not position then
			return
		end
		for _, player in ipairs(Players:GetPlayers()) do
			local p = listener_position(player)
			if p then
				local distance = (position - p).Magnitude
				if distance <= self.range then
					local sound = sound_for(player)
					if sound then
						local gain = math.clamp(1 - (distance / self.range) * 0.8, 0.05, 1)
						sound.Volume = cue_number(cue.volume, 0.4) * gain
						if sound.IsPlaying then sound:Stop() end
						sound.TimePosition = 0
						sound:Play()
					end
				else
					local stale = self.active[player]
					if stale and stale.IsPlaying then stale:Stop() end
				end
			end
		end
	end
	function router:Stop()
		for _, sound in pairs(self.active) do
			if sound and sound.IsPlaying then sound:Stop() end
		end
	end
	-- Pass 60: a listener who leaves mid-cue stops their cue and loses their folder.
	-- Other listeners keep their own Sound and folder untouched.
	function router:Leave(player)
		local sound = self.active[player]
		if sound then
			if sound.IsPlaying then
				sound:Stop()
			end
			sound:Destroy()
			self.active[player] = nil
		end
		if typeof(player) == "Instance" and player.FindFirstChild then
			local gui = player:FindFirstChild("PlayerGui")
			if gui and gui.GetChildren then
				for _, child in ipairs(gui:GetChildren()) do
					if child.Name == WILDLIFE_AUDIO_FOLDER and child:IsA("Folder") then
						child:Destroy()
					end
				end
			end
		end
	end
	function router:Sync(position, range)
		self.position = position
		self.range = range
		for player, sound in pairs(self.active) do
			local p = listener_position(player)
			if (not p or (position - p).Magnitude > range) and sound and sound.IsPlaying then
				sound:Stop()
			end
		end
	end
	setmetatable(router, { __index = function(t, key)
		if key == "IsPlaying" then
			for _, sound in pairs(t.active) do
				if sound and sound.IsPlaying then return true end
			end
			return false
		end
	end })
	return router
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

	local pitch = WildlifeData.pitch_drift(species, index)
	local sound = nil
	local okCue, cue = pcall(SoundAssets.cue, species.cue)
	if okCue and type(cue) == "table" and type(cue.id) == "string" and cue.id ~= "" then
		-- Pass 59: the cue is a listener router, not one world Sound heard by every client.
		-- Pass 60: a missing SoundAsset id is skipped quietly, with one warning per cue name.
		sound = make_listener_router(species, cue, pitch, cue_range(species))
	else
		-- A missing cue must not take the whole world down; the creature remains visible.
		if not warnedCues[species.cue] then
			warnedCues[species.cue] = true
			warn(string.format("[wildlife] cue %s unavailable: %s", species.cue, tostring(cue)))
		end
		sound = nil
	end

	local state: State = {
		species = species,
		model = model,
		root = body,
		index = index,
		cueAt = os.clock() + species.cueInterval * (0.35 + index / species.count),
		sound = sound,
		range = cue_range(species),
		progress = 0,
		startleAt = -math.huge,
		startleX = 0,
		startleZ = 0,
		pitch = pitch,
		label = make_label(body, species, species.size * 1.35),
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

-- Nearest player to a creature, plus the flat direction that points away from them.
-- Players are walked once per creature; the roster is small (19 bodies) and this keeps
-- the startle and the label on one shared read.
local function nearest_player(position: Vector3): (number, Vector3)
	local best = math.huge
	local away = Vector3.zero
	for _, other in Players:GetPlayers() do
		local character = other.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if root and root:IsA("BasePart") then
			local offset = position - root.Position
			local distance = offset.Magnitude
			if distance < best then
				best = distance
				local flat = Vector3.new(offset.X, 0, offset.Z)
				away = if flat.Magnitude > 0.01 then flat.Unit else Vector3.zero
			end
		end
	end
	return best, away
end

local function update(delta: number): ()
	local now = os.clock()
	local step = math.clamp(delta, 0, 0.25)
	for _, state in states do
		local species = state.species
		-- A pause slows the travelling clock, so the creature stops where it stands and
		-- resumes the same ring afterwards. The orbit helper itself is untouched.
		state.progress += step * WildlifeData.pause_factor(species, state.index, now)
		local point = placed(species, WildlifeData.orbit(species, state.index, state.progress))
		local baseY = point.y + (if species.kind == "walker" then species.size * 0.88 else 0)
		local position = Vector3.new(point.x, baseY, point.z)

		local distance, away = nearest_player(position)
		local inZone = distance <= state.range
		local sinceStartle = now - state.startleAt
		local hop = WildlifeData.startle_hop(species, sinceStartle)
		local scurry = WildlifeData.scurry(species, sinceStartle, state.startleX, state.startleZ)
		position += Vector3.new(scurry.x, WildlifeData.hop(species, state.index, now) + hop, scurry.z)

		local angle = species.phase + state.progress * species.speed / species.radius
		local tangent = Vector3.new(-math.sin(angle), 0, math.cos(angle))
		-- The primitive models put their head on local +Z. CFrame.lookAt aims its local
		-- -Z at the target, so aim at the point behind the creature to face it forward.
		local cf = CFrame.lookAt(position, position - tangent)
		cf = cf * CFrame.Angles(0, 0, math.rad(WildlifeData.lean(species, state.index, now)))
		if species.kind == "flyer" then
			cf = cf * CFrame.Angles(0, 0, math.sin(now * 1.7 + species.phase) * math.rad(12))
		end
		state.model:PivotTo(cf)
		if state.sound and state.sound.Sync then
			state.sound:Sync(position, state.range)
		end

		-- Pass 58: a creature calls only while a player is in its zone. With nobody in range
		-- the cue stays silent and cueAt moves forward, so an arrival never gets a queued burst.
		if state.sound then
			if not inZone then
				state.cueAt = now + species.cueInterval
				if state.sound.IsPlaying then
					state.sound:Stop()
				end
			else
				-- A startle is a reaction, not a second call loop: one chirp, then a 2.6 s rest.
				if distance <= WildlifeData.startle_radius(species) and sinceStartle > 2.6 then
					state.startleAt = now
					state.startleX = away.X
					state.startleZ = away.Z
					state.sound:Play()
					state.cueAt = now + species.cueInterval
				end
				if now >= state.cueAt then
					if not state.sound.IsPlaying then
						state.sound:Play()
					end
					state.cueAt = now + species.cueInterval
				end
			end
		end
		if state.label then
			state.label.Enabled = distance <= 26
		end
	end
end

local Wildlife = {}

function Wildlife.build(parent: Instance): Folder
	-- A second build must not leave a duplicate roster moving in place. Tear the previous
	-- folder down first; its prompts and labels go with it.
	if folder and folder.Parent then
		folder:Destroy()
	end
	states = {}
	local built = Instance.new("Folder")
	built.Name = "Wildlife"
	built.Parent = parent
	built:SetAttribute("SpeciesCount", #WildlifeData.list())
	folder = built
	states = {}
	for _, species in WildlifeData.list() do
		for index = 1, species.count do
			-- Pass 60: one bad cue or model must not break the rest of the zone wildlife.
			local ok, state = pcall(build_one, species, index)
			if ok and state then
				table.insert(states, state)
			end
		end
	end
	built:SetAttribute("CreatureCount", #states)
	return built
end

function Wildlife.start(ctx: Context?): ()
	context = ctx
	if not removingConnection and Players.PlayerRemoving then
		removingConnection = Players.PlayerRemoving:Connect(function(player)
			for _, state in ipairs(states) do
				if state.sound and state.sound.Leave then
					state.sound:Leave(player)
				end
			end
		end)
	end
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
	if removingConnection then
		removingConnection:Disconnect()
		removingConnection = nil
	end
end

return Wildlife
