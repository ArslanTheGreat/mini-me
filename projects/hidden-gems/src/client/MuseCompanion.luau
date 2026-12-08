--!strict
-- The local Muse spirit. This is presentation only: the server owns the chosen Muse and
-- the bond points, while this module turns the replicated attributes into a small gem
-- constellation that floats behind the player. It is intentionally local, like PartyTrail,
-- so a cosmetic companion cannot affect movement, collision or networking authority.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining"))
local Muses = require(Shared:WaitForChild("Muses"))

local player = Players.LocalPlayer
local MuseCompanion = {}

local model: Model? = nil
local ring: Model? = nil
local connection: RBXScriptConnection? = nil
local characterConnection: RBXScriptConnection? = nil
local attributeConnections: { RBXScriptConnection } = {}
local current: CFrame? = nil
local elapsed = 0

local function bonds(): { [string]: number }
	local data = player:GetAttribute("MuseData")
	if typeof(data) ~= "string" then
		return {}
	end
	return Muses.decode(data)
end

local function muse_id(): string
	local id = player:GetAttribute("MuseId")
	return if typeof(id) == "string" then id else ""
end

local function make_part(
	parent: Instance,
	name: string,
	size: Vector3,
	cframe: CFrame,
	color: Color3,
	material: Enum.Material,
	transparency: number?
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.CFrame = cframe
	item.Color = color
	item.Material = material
	item.Transparency = transparency or 0
	item.Anchored = true
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.CastShadow = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function destroy(): ()
	if model then
		model:Destroy()
		model = nil
	end
	ring = nil
	current = nil
end

local function build(id: string, rank: number): ()
	local gem = Mining.by_id(id)
	if not gem then
		return
	end
	local color = Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])
	local deep = color:Lerp(Color3.fromRGB(12, 16, 30), 0.35)
	local warm = color:Lerp(Color3.fromRGB(255, 255, 255), 0.22)

	local spirit = Instance.new("Model")
	spirit.Name = "GemMuseSpirit"
	spirit:SetAttribute("MuseId", id)
	spirit:SetAttribute("MuseRank", rank)
	spirit:SetAttribute("LocalOnly", true)
	spirit.Parent = workspace
	model = spirit

	local core = make_part(
		spirit,
		"Core",
		Vector3.new(1.05, 1.05, 1.05),
		CFrame.new(),
		color,
		Enum.Material.Glass,
		0.18
	)
	core.Shape = Enum.PartType.Ball
	-- Pin the pivot to the core. Without a PrimaryPart, Model:PivotTo uses the model's
	-- WorldPivot, which is correct today but easy to break if a child is ever offset.
	spirit.PrimaryPart = core

	-- Six crystal shards read as a faceted gem from any camera angle. They are anchored
	-- and moved together, so there are no constraints or network ownership to maintain.
	for index = 1, 6 do
		local angle = (index - 1) * math.pi / 3
		local height = if index % 2 == 0 then 0.24 else -0.18
		local cframe = CFrame.new(math.cos(angle) * 0.82, height, math.sin(angle) * 0.82)
			* CFrame.Angles(math.rad(24), -angle, math.rad(18))
		make_part(
			spirit,
			string.format("Shard%d", index),
			Vector3.new(0.22, 0.94, 0.22),
			cframe,
			if index % 3 == 0 then warm else color,
			Enum.Material.Neon,
			0.08
		)
	end

	local light = Instance.new("PointLight")
	light.Name = "MuseGlow"
	light.Color = color
	light.Brightness = 0.85 + rank * 0.08
	light.Range = 8 + rank
	light.Shadows = false
	light.Parent = core

	local attachment0 = Instance.new("Attachment")
	attachment0.Name = "MuseTrailTop"
	attachment0.Position = Vector3.new(0, 0.55, 0)
	attachment0.Parent = core
	local attachment1 = Instance.new("Attachment")
	attachment1.Name = "MuseTrailBottom"
	attachment1.Position = Vector3.new(0, -0.55, 0)
	attachment1.Parent = core
	local trail = Instance.new("Trail")
	trail.Name = "MuseTrail"
	trail.Attachment0 = attachment0
	trail.Attachment1 = attachment1
	trail.Color = ColorSequence.new(color, deep)
	trail.LightEmission = 0.55
	trail.Lifetime = 0.35
	trail.MinLength = 0.08
	trail.FaceCamera = true
	trail.WidthScale = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0.8),
		NumberSequenceKeypoint.new(1, 0),
	})
	trail.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0.35),
		NumberSequenceKeypoint.new(1, 1),
	})
	trail.Parent = spirit

	local orbit = Instance.new("Model")
	orbit.Name = "MuseOrbit"
	-- The orbit is posed in world space after the spirit pivot; pin its own pivot to the
	-- core origin so a parent pivot cannot apply a second translation.
	orbit.WorldPivot = CFrame.new()
	orbit.Parent = spirit
	ring = orbit
	for index = 1, 8 do
		local angle = (index - 1) * math.pi / 4
		make_part(
			orbit,
			string.format("Orbit%d", index),
			Vector3.new(0.16, 0.16, 0.16),
			CFrame.new(math.cos(angle) * 1.65, 0, math.sin(angle) * 1.65),
			if index % 2 == 0 then warm else color,
			Enum.Material.Neon,
			0.05
		)
	end
	-- Rank three widens the constellation into a second, tilted halo. Rank five adds a
	-- soft particle crown; both are visual only and never alter mining.
	if rank >= 3 then
		for index = 1, 6 do
			local angle = (index - 1) * math.pi / 3
			make_part(
				orbit,
				string.format("Halo%d", index),
				Vector3.new(0.12, 0.12, 0.12),
				CFrame.new(math.cos(angle) * 1.35, 0.55, math.sin(angle) * 1.35),
				warm,
				Enum.Material.Neon,
				0.12
			)
		end
	end
	if rank >= 5 then
		local sparkles = Instance.new("ParticleEmitter")
		sparkles.Name = "MuseCrown"
		sparkles.Color = ColorSequence.new(color, warm)
		sparkles.LightEmission = 0.8
		sparkles.Size = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.12),
			NumberSequenceKeypoint.new(1, 0),
		})
		sparkles.Transparency = NumberSequence.new(0.15)
		sparkles.Lifetime = NumberRange.new(0.8, 1.6)
		sparkles.Rate = 7
		sparkles.Speed = NumberRange.new(0.2, 0.8)
		sparkles.SpreadAngle = Vector2.new(180, 180)
		sparkles.Parent = core
	end

	current = nil
	elapsed = 0
end

local function refresh(): ()
	local id = muse_id()
	local rank = if id ~= "" then Muses.rank(bonds()[id] or 0) else 0
	if id == "" or rank < 1 then
		destroy()
		return
	end
	if model and model:GetAttribute("MuseId") == id and model:GetAttribute("MuseRank") == rank then
		return
	end
	destroy()
	build(id, rank)
end

local function update(delta: number): ()
	if not model or not model.Parent then
		return
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return
	end
	elapsed += delta
	local bob = math.sin(elapsed * 2.4) * 0.16
	local target = root.CFrame * CFrame.new(2.15, 0.55 + bob, 1.75)
	if current == nil or (current.Position - target.Position).Magnitude > 30 then
		current = target
	else
		current = current:Lerp(target, 1 - math.exp(-delta * 7))
	end
	model:PivotTo(current * CFrame.Angles(0, elapsed * 0.55, 0))
	if ring and ring.Parent then
		ring:PivotTo(current * CFrame.Angles(math.rad(14), -elapsed * 1.25, math.rad(8)))
	end
end

function MuseCompanion.start(): ()
	if connection then
		return
	end
	characterConnection = player.CharacterAdded:Connect(function()
		current = nil
		task.defer(refresh)
	end)
	for _, name in { "MuseId", "MuseData", "MuseRank" } do
		table.insert(attributeConnections, player:GetAttributeChangedSignal(name):Connect(refresh))
	end
	connection = RunService.Heartbeat:Connect(update)
	refresh()
end

function MuseCompanion.stop(): ()
	if connection then
		connection:Disconnect()
		connection = nil
	end
	if characterConnection then
		characterConnection:Disconnect()
		characterConnection = nil
	end
	for _, item in attributeConnections do
		item:Disconnect()
	end
	table.clear(attributeConnections)
	destroy()
end

return MuseCompanion
