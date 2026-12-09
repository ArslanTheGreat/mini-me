--!strict
-- Server-owned Gem Muse summon. The selected Muse becomes a replicated girl who follows
-- the player, so every client sees her. The server validates the bond rank, owns the
-- cooldown and cleans up on recall, respawn and leave. The client only sends the intent
-- through the existing HiddenGemsAction remote.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining"))
local Muses = require(Shared:WaitForChild("Muses"))
local MuseGirl = require(Shared:WaitForChild("MuseGirl"))

export type Context = {
	get_muse: (player: Player) -> (string?, number),
	notify: (player: Player, message: string) -> (),
}

type Companion = {
	model: Model,
	orbit: Model,
	bob: number,
}

local MATERIALS: { [string]: Enum.Material } = {
	SmoothPlastic = Enum.Material.SmoothPlastic,
	Fabric = Enum.Material.Fabric,
	Neon = Enum.Material.Neon,
	Glass = Enum.Material.Glass,
	Metal = Enum.Material.Metal,
}

local MuseSummon = {}
local companions: { [Player]: Companion } = {}
local lastSummon: { [Player]: number } = {}
local context: Context? = nil
local COOLDOWN = 5

local function make_part(spec: MuseGirl.Part, parent: Instance): Part
	local item = Instance.new("Part")
	item.Name = spec.name
	if spec.shape == "Cylinder" then
		item.Size = Vector3.new(spec.size[2], spec.size[1], spec.size[3])
		item.Shape = Enum.PartType.Cylinder
		item.CFrame = CFrame.new(spec.offset[1], spec.offset[2], spec.offset[3])
			* CFrame.Angles(math.rad(spec.rot[1]), math.rad(spec.rot[2]), math.rad(spec.rot[3] - 90))
	else
		item.Size = Vector3.new(spec.size[1], spec.size[2], spec.size[3])
		if spec.shape == "Ball" then
			if spec.size[1] == spec.size[2] and spec.size[2] == spec.size[3] then
				item.Shape = Enum.PartType.Ball
			else
				local mesh = Instance.new("SpecialMesh")
				mesh.MeshType = Enum.MeshType.Sphere
				mesh.Parent = item
			end
		end
		item.CFrame = CFrame.new(spec.offset[1], spec.offset[2], spec.offset[3])
			* CFrame.Angles(math.rad(spec.rot[1]), math.rad(spec.rot[2]), math.rad(spec.rot[3]))
	end
	item.Color = Color3.fromRGB(spec.color[1], spec.color[2], spec.color[3])
	item.Material = MATERIALS[spec.material] or Enum.Material.SmoothPlastic
	item.Transparency = spec.transparency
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

local function play_summon(root: Model, color: Color3): ()
	local at = root:GetPivot().Position
	local folder = Instance.new("Folder")
	folder.Name = "MuseSummonFX"
	folder.Parent = workspace

	local ring = Instance.new("Part")
	ring.Name = "SummonRing"
	ring.Shape = Enum.PartType.Cylinder
	ring.Size = Vector3.new(0.16, 2.60, 2.60)
	ring.CFrame = CFrame.new(at + Vector3.new(0, 0.50, 0)) * CFrame.Angles(0, 0, math.rad(90))
	ring.Color = color
	ring.Material = Enum.Material.Neon
	ring.Transparency = 0.15
	ring.Anchored = true
	ring.CanCollide = false
	ring.CanQuery = false
	ring.CanTouch = false
	ring.Parent = folder

	local beam = Instance.new("Part")
	beam.Name = "SummonBeam"
	beam.Size = Vector3.new(1.60, 8.00, 1.60)
	beam.CFrame = CFrame.new(at + Vector3.new(0, 4.0, 0))
	beam.Color = color
	beam.Material = Enum.Material.Neon
	beam.Transparency = 0.55
	beam.Anchored = true
	beam.CanCollide = false
	beam.CanQuery = false
	beam.CanTouch = false
	beam.Parent = folder

	local shards: { Part } = {}
	for index = 1, 10 do
		local angle = (index - 1) * math.pi / 5
		local shard = Instance.new("Part")
		shard.Name = "SummonShard" .. index
		shard.Size = Vector3.new(0.12, 0.40, 0.12)
		shard.CFrame = CFrame.new(at + Vector3.new(math.cos(angle) * 3.2, 0.8 + (index % 3) * 0.7, math.sin(angle) * 3.2))
			* CFrame.Angles(math.rad(index * 11), math.rad(angle), math.rad(index * 7))
		shard.Color = color
		shard.Material = Enum.Material.Neon
		shard.Anchored = true
		shard.CanCollide = false
		shard.CanQuery = false
		shard.CanTouch = false
		shard.Parent = folder
		table.insert(shards, shard)
	end

	local info = TweenInfo.new(0.9, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)
	TweenService:Create(ring, info, { Size = Vector3.new(0.16, 3.6, 3.6), Transparency = 1 }):Play()
	TweenService:Create(beam, info, { Transparency = 1 }):Play()
	for _, shard in shards do
		TweenService:Create(shard, info, {
			CFrame = CFrame.new(at + Vector3.new(0, 2.85, 0)),
			Transparency = 1,
		}):Play()
	end
	task.delay(1.15, function()
		folder:Destroy()
	end)
end

local function remove(player: Player): ()
	local companion = companions[player]
	if companion then
		companion.model:Destroy()
		companions[player] = nil
	end
	player:SetAttribute("MuseActive", false)
end

local function build(player: Player, id: string, rank: number): boolean
	local plan = MuseGirl.plan(id, rank)
	local gem = Mining.by_id(id)
	if not plan or not gem then
		return false
	end
	local color = Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])
	local girl = Instance.new("Model")
	girl.Name = "GemMuseSummon"
	girl:SetAttribute("MuseId", id)
	girl:SetAttribute("MuseRank", rank)
	girl:SetAttribute("MuseOwner", player.UserId)

	local orbit = Instance.new("Model")
	orbit.Name = "MuseOrbit"
	orbit.WorldPivot = CFrame.new()
	orbit.Parent = girl

	local rootPart: Part? = nil
	for _, spec in plan.parts do
		local parent: Instance = if spec.orbit then orbit else girl
		local item = make_part(spec, parent)
		if spec.name == "Root" then
			rootPart = item
		elseif spec.name == "ChestGem" then
			local light = Instance.new("PointLight")
			light.Name = "MuseGlow"
			light.Color = color
			light.Brightness = 0.9 + rank * 0.12
			light.Range = 7 + rank
			light.Shadows = false
			light.Parent = item
		end
	end
	if not rootPart then
		girl:Destroy()
		return false
	end
	girl.PrimaryPart = rootPart
	girl.WorldPivot = CFrame.new()
	girl.Parent = workspace:FindFirstChild("HiddenGemsWorld") or workspace
	companions[player] = { model = girl, orbit = orbit, bob = 0 }
	play_summon(girl, color)
	return true
end

function MuseSummon.summon(player: Player): boolean
	local ctx = context
	if not ctx then
		return false
	end
	if os.clock() - (lastSummon[player] or 0) < COOLDOWN then
		return false
	end
	local id, rank = ctx.get_muse(player)
	if not id or rank < 1 then
		return false
	end
	lastSummon[player] = os.clock()
	remove(player)
	if not build(player, id, rank) then
		return false
	end
	local muse = Muses.by_id(id)
	player:SetAttribute("MuseActive", true)
	player:SetAttribute("MuseName", if muse then muse.name else id)
	ctx.notify(player, string.format("%s answers your call", if muse then muse.name else "The Muse"))
	return true
end

function MuseSummon.dismiss(player: Player): ()
	local ctx = context
	remove(player)
	if ctx then
		ctx.notify(player, "Muse recalled")
	end
end

function MuseSummon.start(ctx: Context): ()
	context = ctx
	Players.PlayerRemoving:Connect(function(player)
		remove(player)
		lastSummon[player] = nil
	end)
	if not RunService:IsRunning() then
		return
	end
	local accumulator = 0
	RunService.Heartbeat:Connect(function(delta)
		accumulator += delta
		if accumulator < 0.1 then
			return
		end
		accumulator = 0
		for player, companion in pairs(companions) do
			local character = player.Character
			local root = character and character:FindFirstChild("HumanoidRootPart")
			if not character or not root or not root:IsA("BasePart") or not companion.model.Parent then
				if not player.Parent then
					remove(player)
				end
				continue
			end
			local foot = character:FindFirstChild("LeftFoot") or character:FindFirstChild("Left Leg")
			local groundY = if foot and foot:IsA("BasePart") then foot.Position.Y - foot.Size.Y / 2 else root.Position.Y - 2.5
			companion.bob += 0.15
			local target = root.CFrame * CFrame.new(2.15, 0, 1.75)
			local position = Vector3.new(target.X, groundY + math.sin(companion.bob) * 0.10, target.Z)
			local flatTarget = Vector3.new(root.Position.X, position.Y, root.Position.Z)
			local facing = if (flatTarget - position).Magnitude > 0.01 then CFrame.lookAt(position, flatTarget) else CFrame.new(position)
			companion.model:PivotTo(facing)
			companion.orbit:PivotTo(facing * CFrame.Angles(0, -companion.bob * 0.9, 0))
		end
	end)
end

return MuseSummon
