--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/VerdantRoots  [ModuleScript]
-- Client effect for Verdant - Root Answer. Nothing is made until the server sends the fire message.
-- One workspace folder, at most 20 anchored non-collidable parts, no overlay, no screen effect.

local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer

local Roots = {}

Roots.FOLDER = "HG_VerdantRoots"
Roots.MAX_PARTS = 20
Roots.TARGETS = 3
Roots.SPOKES = 8
Roots.BANDS = 3
Roots.HOLD = 3.0
Roots.DURATION = 5.0
Roots.FADE = 0.4
Roots.GREEN = Color3.fromRGB(96, 124, 78)
Roots.BAND_GREEN = Color3.fromRGB(116, 168, 92)

local active = nil

function Roots.playing(): boolean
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
	if state.folder then
		pcall(function()
			state.folder:Destroy()
		end)
	end
end

-- payload.roots is the list of world positions the server locked (up to three).
function Roots.play(payload: any): boolean
	payload = payload or {}
	local raw = payload.roots
	if type(raw) ~= "table" then
		return false
	end
	local targets = {}
	for index = 1, math.min(#raw, Roots.TARGETS) do
		local pos = raw[index]
		if typeof(pos) == "Vector3" and pos.X == pos.X and pos.Y == pos.Y and pos.Z == pos.Z
			and math.abs(pos.X) ~= math.huge and math.abs(pos.Y) ~= math.huge and math.abs(pos.Z) ~= math.huge then
			table.insert(targets, pos)
		end
	end
	if #targets == 0 then
		return false
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not root or not humanoid or humanoid.Health <= 0 then
		return false
	end
	stop()

	local folder = Instance.new("Folder")
	folder.Name = Roots.FOLDER
	folder.Parent = workspace
	local state = { folder = folder, parts = {}, bands = {}, lights = {}, links = {} }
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

	-- The caster's floor is a fixed step below the root; roots start there and reach the targets.
	local rootPos = root.Position
	local floor = rootPos - Vector3.new(0, 2.8, 0)
	local points = {}
	for _, pos in ipairs(targets) do
		table.insert(points, Vector3.new(pos.X, math.max(floor.Y + 0.2, pos.Y - 0.8), pos.Z))
	end

	-- 8 root spokes start as 0.4 x 0.4 x 3 and extend to the targets over 0.25 s.
	for index = 1, Roots.SPOKES do
		local target = points[((index - 1) % #points) + 1]
		local angle = (index - 1) / Roots.SPOKES * math.pi * 2
		local from = floor + Vector3.new(math.cos(angle) * 0.7, 0, math.sin(angle) * 0.7)
		local to = target + Vector3.new(math.cos(angle + 0.9) * 0.5, 0, math.sin(angle + 0.9) * 0.5)
		local delta = to - from
		local length = math.max(3, delta.Magnitude)
		local unit = if delta.Magnitude > 0.01 then delta.Unit else Vector3.new(0, 0, -1)
		local startCf = CFrame.lookAt(from + unit * 1.5, from + unit * 3)
		local endCf = CFrame.lookAt(from + unit * (length / 2), from + unit * length)
		local spoke = placePart("Spoke", Vector3.new(0.4, 0.4, 3), startCf, Roots.GREEN, 0.15)
		TweenService:Create(spoke, TweenInfo.new(0.25, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Size = Vector3.new(0.4, 0.4, length),
			CFrame = endCf,
		}):Play()
	end

	-- 3 green bands and one green light on each held target.
	for _, pos in ipairs(targets) do
		local firstBand = nil
		for bandIndex = 1, Roots.BANDS do
			local offset = (bandIndex - 2) * 0.7
			local band = placePart("Band", Vector3.new(0.35, 2.8, 2.8),
				CFrame.new(pos + Vector3.new(0, offset, 0)) * CFrame.Angles(0, 0, math.rad(90)),
				Roots.BAND_GREEN, 0.3, Enum.PartType.Cylinder)
			table.insert(state.bands, band)
			if not firstBand then
				firstBand = band
			end
		end
		local light = Instance.new("PointLight")
		light.Name = "Glow"
		light.Range = 12
		light.Brightness = 1.0
		light.Color = Roots.GREEN
		light.Parent = firstBand
		table.insert(state.lights, light)
	end

	-- The roots pulse on each damage tick (0 s, 1 s, 2 s).
	local function pulse()
		if active ~= state then
			return
		end
		for _, band in ipairs(state.bands) do
			if band.Parent then
				TweenService:Create(band, TweenInfo.new(0.12), { Transparency = 0.05 }):Play()
				task.delay(0.14, function()
					if band.Parent and active == state then
						TweenService:Create(band, TweenInfo.new(0.18), { Transparency = 0.3 }):Play()
					end
				end)
			end
		end
		for _, light in ipairs(state.lights) do
			if light.Parent then
				TweenService:Create(light, TweenInfo.new(0.12), { Brightness = 1.5 }):Play()
				task.delay(0.14, function()
					if light.Parent and active == state then
						TweenService:Create(light, TweenInfo.new(0.18), { Brightness = 1.0 }):Play()
					end
				end)
			end
		end
	end
	pulse()
	task.delay(1.0, pulse)
	task.delay(2.0, pulse)

	-- From 3.0 s to 5.0 s the roots fade over 0.4 s while the targets move slowed.
	task.delay(Roots.HOLD, function()
		if active ~= state then
			return
		end
		for _, part in ipairs(state.parts) do
			if part.Parent then
				TweenService:Create(part, TweenInfo.new(Roots.FADE), { Transparency = 1 }):Play()
			end
		end
	end)

	state.links[#state.links + 1] = humanoid.Died:Connect(finish)
	state.links[#state.links + 1] = player.CharacterRemoving:Connect(finish)
	task.delay(Roots.DURATION, finish)
	return true
end

return Roots
