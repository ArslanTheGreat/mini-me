--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/RadiantRing  [ModuleScript]
-- Client visual for Radiant - Dawn Hold. A warm ground ring, light only, on this client.
-- Nothing is made until the server fires. One workspace folder, at most 10 anchored non-collidable parts,
-- no GUI, no overlay, no screen colour effect, and no view write.

local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer

local Rings = {}

Rings.FOLDER = "HG_RadiantRing"
Rings.MAX_PARTS = 10
Rings.RINGS = 2
Rings.RAYS = 8
Rings.DURATION = 8.0
Rings.FADE = 0.5
-- Warm lamp and landing-ring colours, reused from the plaza gold and the core glow.
Rings.WARM = Color3.fromRGB(255, 214, 120)
Rings.WARM_HOT = Color3.fromRGB(255, 236, 180)
Rings.LIGHT_RANGE = 16
Rings.LIGHT_BRIGHTNESS = 1.2
Rings.RADIUS = 5.0

local active = nil

function Rings.playing(): boolean
	return active ~= nil
end

local function stop()
	local state = active
	if not state then
		return
	end
	active = nil
	for _, link in ipairs(state.links) do
		pcall(function()
			link:Disconnect()
		end)
	end
	for _, tween in ipairs(state.tweens) do
		pcall(function()
			tween:Cancel()
		end)
	end
	if state.folder then
		pcall(function()
			state.folder:Destroy()
		end)
	end
	player:SetAttribute("HG_DawnRingSeconds", 0)
	player:SetAttribute("HG_DawnRingParts", 0)
	player:SetAttribute("HG_DawnRingActive", false)
end

function Rings.play(payload: any): boolean
	payload = payload or {}
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not root or not humanoid or humanoid.Health <= 0 then
		return false
	end
	stop()

	local folder = Instance.new("Folder")
	folder.Name = Rings.FOLDER
	folder.Parent = workspace
	local state = { folder = folder, parts = {}, lights = {}, links = {}, tweens = {} }
	active = state

	local function placePart(name: string, size: Vector3, cf: CFrame, color: Color3, transparency: number, shape): Part
		local p = Instance.new("Part")
		p.Name = name
		p.Anchored = true
		p.CanCollide = false
		p.CanQuery = false
		p.CanTouch = false
		p.CastShadow = false
		p.Material = Enum.Material.Neon
		p.Color = color
		p.Transparency = transparency
		p.Size = size
		p.CFrame = cf
		if shape then
			p.Shape = shape
		end
		p.Parent = folder
		table.insert(state.parts, p)
		return p
	end

	local function finish()
		if active ~= state then
			return
		end
		stop()
	end

	local rootPos = root.Position
	local floor = rootPos - Vector3.new(0, 2.8, 0)

	-- Two concentric warm rings flat on the floor, then 8 small bright rays around the outer ring.
	local radii = { Rings.RADIUS, Rings.RADIUS * 0.64 }
	for index, radius in ipairs(radii) do
		local ring = placePart("Ring", Vector3.new(0.14, radius * 2, radius * 2),
			CFrame.new(floor + Vector3.new(0, 0.12 + (index - 1) * 0.04, 0)) * CFrame.Angles(0, 0, math.rad(90)),
			if index == 1 then Rings.WARM else Rings.WARM_HOT, if index == 1 then 0.35 else 0.5, Enum.PartType.Cylinder)
		local pulse = TweenService:Create(ring,
			TweenInfo.new(0.9, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1, true),
			{ Transparency = 0.15, Size = Vector3.new(0.14, radius * 2 + 0.15, radius * 2 + 0.15) })
		pulse:Play()
		table.insert(state.tweens, pulse)
	end
	for index = 1, Rings.RAYS do
		local angle = (index - 1) / Rings.RAYS * math.pi * 2
		local at = floor + Vector3.new(math.cos(angle) * Rings.RADIUS, 0.18, math.sin(angle) * Rings.RADIUS)
		placePart("Ray", Vector3.new(0.28, 0.08, 0.86), CFrame.new(at) * CFrame.Angles(0, -angle, 0),
			Rings.WARM_HOT, 0.25)
	end

	local outer = state.parts[1]
	for _ = 1, 4 do
		local light = Instance.new("PointLight")
		light.Name = "Glow"
		light.Range = Rings.LIGHT_RANGE
		light.Brightness = Rings.LIGHT_BRIGHTNESS
		light.Color = Rings.WARM_HOT
		light.Parent = outer
		table.insert(state.lights, light)
	end

	task.delay(math.max(0, Rings.DURATION - Rings.FADE), function()
		if active ~= state then
			return
		end
		for _, part in ipairs(state.parts) do
			if part.Parent then
				TweenService:Create(part, TweenInfo.new(Rings.FADE), { Transparency = 1 }):Play()
			end
		end
		for _, light in ipairs(state.lights) do
			if light.Parent then
				TweenService:Create(light, TweenInfo.new(Rings.FADE), { Brightness = 0 }):Play()
			end
		end
	end)

	state.links[#state.links + 1] = humanoid.Died:Connect(finish)
	state.links[#state.links + 1] = player.CharacterRemoving:Connect(finish)
	task.delay(Rings.DURATION, finish)
	player:SetAttribute("HG_DawnRingActive", true)
	player:SetAttribute("HG_DawnRingSeconds", Rings.DURATION)
	player:SetAttribute("HG_DawnRingParts", #state.parts)
	print(string.format("[RadiantRing] Dawn Hold on: %.1f s warm ring, %d parts, %d lights, 0 new GUI",
		Rings.DURATION, #state.parts, #state.lights))
	return true
end

return Rings
