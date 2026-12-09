--!strict
-- Server-owned mythical sightings. The LivingWorld already builds and moves the three
-- mythical bodies; this module only attaches a timed sighting to the existing body:
-- a pillar of light, a ground ring, a Photograph prompt and the player attributes.
-- It never builds a second creature and never destroys the LivingWorld model.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mythicals = require(Shared:WaitForChild("Mythicals"))

export type Context = {
	notify: ((player: Player, message: string) -> ())?,
}

type Sighting = {
	mythical: Mythicals.Mythical,
	model: Model,
	root: BasePart,
	beam: Part,
	ring: Part,
	prompt: ProximityPrompt,
	serial: number,
	endsAt: number,
}

local context: Context? = nil
local folder: Folder? = nil
local sighting: Sighting? = nil
local cycle = 0
local connection: RBXScriptConnection? = nil
local playerAdded: RBXScriptConnection? = nil
local SIGHTING_SECONDS = 180
local GAP_SECONDS = 45
local BEAM_HEIGHT = 70

local function part(parent: Instance, name: string, size: Vector3, color: Color3, material: Enum.Material): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.Color = color
	item.Material = material
	item.Anchored = true
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function colors(mythical: Mythicals.Mythical): (Color3, Color3)
	return Color3.fromRGB(mythical.color[1], mythical.color[2], mythical.color[3]),
		Color3.fromRGB(mythical.accent[1], mythical.accent[2], mythical.accent[3])
end

local function model_for(mythical: Mythicals.Mythical): Model?
	local found = workspace:FindFirstChild("Mythical_" .. mythical.id, true)
	return if found and found:IsA("Model") then found else nil
end

local function set_attributes(player: Player, current: Sighting): ()
	player:SetAttribute("MythicalSighting", current.mythical.name)
	player:SetAttribute("MythicalBiome", current.mythical.biome)
	player:SetAttribute("MythicalEnds", current.endsAt)
	player:SetAttribute("MythicalSerial", current.serial)
	player:SetAttribute("MythicalModel", current.model.Name)
end

local function clear_attributes(player: Player): ()
	player:SetAttribute("MythicalSighting", nil)
	player:SetAttribute("MythicalBiome", nil)
	player:SetAttribute("MythicalEnds", nil)
	player:SetAttribute("MythicalSerial", nil)
	player:SetAttribute("MythicalModel", nil)
end

local function photograph(player: Player): ()
	local current = sighting
	if not current then
		return
	end
	local scans = player:GetAttribute("Scans")
	player:SetAttribute("Scans", (if type(scans) == "number" then scans else 0) + 1)
	player:SetAttribute("MythicalReveal", current.serial)
	player:SetAttribute("MythicalModel", current.model.Name)
	local _, accent = colors(current.mythical)
	local flash = part(folder or workspace, "SightingFlash", Vector3.new(current.mythical.size * 1.4, current.mythical.size * 1.4, current.mythical.size * 1.4), accent, Enum.Material.Neon)
	flash.Shape = Enum.PartType.Ball
	flash.Position = current.root.Position
	flash.Transparency = 0.2
	TweenService:Create(flash, TweenInfo.new(0.8, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Transparency = 1,
		Size = flash.Size * 1.8,
	}):Play()
	task.delay(0.9, function()
		flash:Destroy()
	end)
	if context and context.notify then
		for _, other in Players:GetPlayers() do
			context.notify(other, string.format("%s photographed %s", player.DisplayName, current.mythical.name))
		end
	end
end

local function spawn(): ()
	local list = Mythicals.list()
	local mythical = list[cycle % #list + 1]
	cycle += 1
	local model = model_for(mythical)
	if not model then
		warn(string.format("[mythical] no LivingWorld body for %s", mythical.id))
		return
	end
	local root = model.PrimaryPart or model:FindFirstChildWhichIsA("BasePart")
	if not root then
		warn(string.format("[mythical] no root part for %s", mythical.id))
		return
	end
	local at = root.Position
	local _, accent = colors(mythical)
	local beam = part(folder or workspace, "SightingBeam", Vector3.new(BEAM_HEIGHT, 2.4, 2.4), accent, Enum.Material.Neon)
	beam.Transparency = 0.65
	beam.CFrame = CFrame.new(at + Vector3.new(0, BEAM_HEIGHT / 2, 0)) * CFrame.Angles(0, 0, math.rad(90))
	local ring = part(folder or workspace, "SightingRing", Vector3.new(0.3, mythical.size * 2.4, mythical.size * 2.4), accent, Enum.Material.Neon)
	ring.Transparency = 0.3
	ring.CFrame = CFrame.new(at - Vector3.new(0, mythical.size * 0.5, 0)) * CFrame.Angles(0, 0, math.rad(90))
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "PhotographPrompt"
	prompt.ActionText = "Photograph"
	prompt.ObjectText = mythical.name
	prompt.HoldDuration = 0.6
	prompt.MaxActivationDistance = 40
	prompt.RequiresLineOfSight = false
	prompt.Parent = root
	prompt.Triggered:Connect(photograph)
	local current: Sighting = {
		mythical = mythical,
		model = model,
		root = root,
		beam = beam,
		ring = ring,
		prompt = prompt,
		serial = os.time(),
		endsAt = os.time() + SIGHTING_SECONDS,
	}
	sighting = current
	for _, player in Players:GetPlayers() do
		set_attributes(player, current)
	end
	if context and context.notify then
		for _, player in Players:GetPlayers() do
			context.notify(player, string.format("MYTHICAL SIGHTING · %s in %s", mythical.name, mythical.biome))
		end
	end
end

local function despawn(): ()
	local current = sighting
	if not current then
		return
	end
	current.beam:Destroy()
	current.ring:Destroy()
	current.prompt:Destroy()
	sighting = nil
	for _, player in Players:GetPlayers() do
		clear_attributes(player)
	end
end

local function update(): ()
	local current = sighting
	if not current then
		return
	end
	local at = current.root.Position
	current.beam.CFrame = CFrame.new(at + Vector3.new(0, BEAM_HEIGHT / 2, 0)) * CFrame.Angles(0, 0, math.rad(90))
	current.ring.CFrame = CFrame.new(at - Vector3.new(0, current.mythical.size * 0.5, 0)) * CFrame.Angles(0, 0, math.rad(90))
end

local MythicalSightings = {}

function MythicalSightings.start(ctx: Context?): ()
	context = ctx
	if connection then
		return
	end
	folder = Instance.new("Folder")
	folder.Name = "MythicalSightings"
	folder.Parent = workspace
	spawn()
	playerAdded = Players.PlayerAdded:Connect(function(player)
		local current = sighting
		if current then
			set_attributes(player, current)
		end
	end)
	task.spawn(function()
		while folder and folder.Parent do
			task.wait(SIGHTING_SECONDS)
			despawn()
			task.wait(GAP_SECONDS)
			if folder and folder.Parent then
				spawn()
			end
		end
	end)
	connection = RunService.Heartbeat:Connect(update)
end

function MythicalSightings.stop(): ()
	if connection then
		connection:Disconnect()
		connection = nil
	end
	if playerAdded then
		playerAdded:Disconnect()
		playerAdded = nil
	end
	despawn()
	if folder then
		folder:Destroy()
		folder = nil
	end
end

return MythicalSightings
