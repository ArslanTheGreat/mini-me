--!nonstrict
-- StarterPlayerScripts/BetaClient/WorldMotion
-- One heartbeat for the whole world. Effects are built once into workspace.WorldFX and kept; the
-- world streams, so the lists grow as parts arrive and never rescan every frame. Anything past its
-- own distance limit goes quiet. Water reads from 100 studs; plants, lanterns and seams only move
-- near the player.

local RunService = game:GetService("RunService")

-- Pass 6 round 11: read the live camera each tick, so a late or replaced camera moves culling
-- from the origin to the player's real view.
local function liveCamera()
	return workspace.CurrentCamera
end

local FX = workspace:FindFirstChild("WorldFX")
if not FX then
	FX = Instance.new("Folder")
	FX.Name = "WorldFX"
	FX.Parent = workspace
end

local water = Instance.new("Folder")
water.Name = "Waterfall"
water.Parent = FX

local wash = Instance.new("Folder")
wash.Name = "WaterWash"
wash.Parent = FX

local RNG = Random.new(47)
local function rng(a: number, b: number): number
	return a + RNG:NextNumber() * (b - a)
end

local function part(parent: Instance, name: string, size: Vector3, cframe: CFrame, colour: Color3, material: Enum.Material, extra: { [string]: any }?): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = cframe
	p.Color = colour
	p.Material = material
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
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

------------------------------------------------------------------------------
-- lists that grow with the streamed world
------------------------------------------------------------------------------

local plants: { any } = {}
local lanterns: { any } = {}
local seams: { any } = {}
local crystals: { any } = {}
local cores: { BasePart } = {}
local chimneys: { BasePart } = {}
local washQuads: { any } = {}
local washLines: { any } = {}
local forged: { [Instance]: boolean } = setmetatable({}, { __mode = "k" }) :: any
local forge: BasePart? = nil
local forgeLight: PointLight? = nil
local smokeAnchors: { any } = {}

local FALL_RANGE = 320
local PLANT_RANGE = 120
local LANTERN_RANGE = 120
local SEAM_RANGE = 90
local CORE_RANGE = 70

local plantWords = { "tree", "bush", "vine", "grass", "fern", "hedge", "bloom", "shrub", "flower" }

local function isPlantModel(m: Instance): boolean
	local lower = string.lower(m.Name)
	for _, key in ipairs(plantWords) do
		if lower:find(key, 1, true) then
			return true
		end
	end
	return false
end

local function addWashSurface(d: BasePart)
	local quad = part(wash, "Wash", Vector3.new(d.Size.X * 0.92, 0.12, d.Size.Z * 0.92), d.CFrame + Vector3.new(0, d.Size.Y / 2 + 0.12, 0), Color3.fromRGB(130, 155, 170), Enum.Material.Glass, { Transparency = 0.8 })
	table.insert(washQuads, { p = quad, base = quad.CFrame, phase = RNG:NextNumber(), source = d })
	local line = part(wash, "WashLine", Vector3.new(d.Size.X * 0.94, 0.35, 1.2), d.CFrame * CFrame.new(0, d.Size.Y / 2 + 0.3, d.Size.Z / 2 - 0.6), Color3.fromRGB(130, 155, 170), Enum.Material.Neon, { Transparency = 0.65 })
	table.insert(washLines, { p = line, base = line.CFrame, phase = RNG:NextNumber(), source = d })
end

local function consider(d: Instance)
	if d:IsA("BasePart") then
		if not forged[d] then
			local n = d.Name
			if n == "Lantern" or n:find("Window light") or n:find("WindowLight") then
				forged[d] = true
				local light = d:FindFirstChildOfClass("PointLight")
				table.insert(lanterns, { p = d, light = light, base = if light then math.min(light.Brightness, 1.5) else 0, phase = RNG:NextNumber() * 6.28 })
			elseif n:find("Crystal") then
				forged[d] = true
				table.insert(crystals, { p = d, phase = RNG:NextNumber() * 6.28, light = d:FindFirstChildOfClass("PointLight") })
			elseif n == "GemCore" then
				forged[d] = true
				table.insert(cores, d)
			elseif n:find("Chimney") or n == "Smoke" or n:find("Smoke stack") then
				forged[d] = true
				table.insert(chimneys, d)
			elseif n:find("ReachStream") or n:find("Jade spring pool") then
				forged[d] = true
				addWashSurface(d)
			elseif n:find("Forge") and not forge then
				forged[d] = true
				forge = d
				local light = Instance.new("PointLight")
				light.Name = "ForgeGlow"
				light.Range = 36
				light.Brightness = 1.2
				light.Color = Color3.fromRGB(255, 146, 62)
				light.Shadows = false
				light.Parent = d
				forgeLight = light
			end
		end
	elseif d:IsA("Model") then
		if not forged[d] then
			if isPlantModel(d) then
				forged[d] = true
				local size = d:GetExtentsSize()
				if size.Y < 60 and size.X < 60 and size.Z < 60 then
					local pivot = d:GetPivot()
					table.insert(plants, { m = d, base = pivot, phase = (pivot.Position.X + pivot.Position.Z) * 0.06, amp = math.clamp(size.Y * 0.012, 0.02, 0.12) })
				end
			elseif d.Name:find("Seam_") then
				forged[d] = true
				local shards = {}
				for _, c in ipairs(d:GetChildren()) do
					if c:IsA("BasePart") and c.Name:find("Shard") and c.Material == Enum.Material.Glass then
						table.insert(shards, { p = c, base = c.Transparency })
					end
				end
				if #shards > 0 then
					table.insert(seams, { m = d, shards = shards, phase = RNG:NextNumber() * 6.28 })
				end
			end
		end
	end
end

local function fullScan()
	for _, d in ipairs(workspace:GetDescendants()) do
		consider(d)
	end
end

workspace.DescendantAdded:Connect(consider)

------------------------------------------------------------------------------
-- 1. the waterfall
------------------------------------------------------------------------------

local face: any = nil
local streaks: { Part } = {}

local function buildFalls()
	if face then
		return
	end
	local falls = workspace:FindFirstChild("HG_SpringveilFalls", true)
	if not falls then
		return
	end
	-- the sheets wrap the cliff in several terraces: pick the z lane with the tallest drop,
	-- that is the curtain the Wellmouth calls the waterfall
	local lanes = {}
	for _, d in ipairs(falls:GetDescendants()) do
		if d:IsA("BasePart") and d.Name:find("Water sheet") then
			local cell = math.round(d.Position.Z / 16)
			local lane = lanes[cell]
			if not lane then
				lane = { cell = cell, minY = 1e9, maxY = -1e9, minX = 1e9, maxX = -1e9, minZ = 1e9, maxZ = -1e9, n = 0 }
				lanes[cell] = lane
			end
			lane.n += 1
			lane.minY = math.min(lane.minY, d.Position.Y - d.Size.Y / 2)
			lane.maxY = math.max(lane.maxY, d.Position.Y + d.Size.Y / 2)
			lane.minX = math.min(lane.minX, d.Position.X - d.Size.X / 2)
			lane.maxX = math.max(lane.maxX, d.Position.X + d.Size.X / 2)
			lane.minZ = math.min(lane.minZ, d.Position.Z - d.Size.Z / 2)
			lane.maxZ = math.max(lane.maxZ, d.Position.Z + d.Size.Z / 2)
		end
	end
	local best = nil
	for _, lane in pairs(lanes) do
		if not best or (lane.maxY - lane.minY) > (best.maxY - best.minY) then
			best = lane
		end
	end
	if not best then
		return
	end
	local midX = (best.minX + best.maxX) / 2
	face = {
		centre = Vector3.new(midX, (best.minY + best.maxY) / 2, best.maxZ + 0.7),
		width = (best.maxX - best.minX) * 0.85,
		top = best.maxY - 2,
		bottom = best.minY + 2,
		z = best.maxZ + 0.7,
	}
	print(string.format("[World] falls face %.0f,%.0f,%.0f width %.0f height %.0f from %d sheets", midX, face.centre.Y, face.z, face.width, face.top - face.bottom, best.n))

	for _ = 1, 40 do
		local s = part(
			water,
			"Streak",
			Vector3.new(rng(0.6, 1.8), rng(14, 26), 0.25),
			CFrame.new(face.centre.X + rng(-face.width / 2, face.width / 2), face.centre.Y, face.z),
			Color3.fromRGB(130, 155, 170),
			Enum.Material.Glass,
			{ Transparency = rng(0.42, 0.68) }
		)
		s:SetAttribute("Speed", rng(45, 80))
		s:SetAttribute("Phase", RNG:NextNumber())
		table.insert(streaks, s)
	end

	local foam = Instance.new("Folder")
	foam.Name = "Foam"
	foam.Parent = water
	for i = 1, 3 do
		local band = part(foam, "FoamBand", Vector3.new(face.width * rng(0.45, 0.7), rng(0.9, 1.6), 0.3), CFrame.new(face.centre.X, face.top, face.z + 0.2), Color3.fromRGB(130, 155, 170), Enum.Material.Neon, { Transparency = 0.55 })
		band:SetAttribute("Phase", (i - 1) / 3)
	end

	for i = 1, 3 do
		part(water, "DarkLane", Vector3.new(rng(2, 4), face.top - face.bottom - 6, 0.2), CFrame.new(face.centre.X + (i - 2) * (face.width / 4), face.centre.Y, face.z + 0.1), Color3.fromRGB(90, 140, 165), Enum.Material.Glass, { Transparency = 0.6 }):SetAttribute("Phase", i / 3)
	end

	local splash = Instance.new("Folder")
	splash.Name = "Splash"
	splash.Parent = water
	for i = 1, 2 do
		local ring = part(splash, "SplashRing", Vector3.new(8, 8, 0.4), CFrame.new(face.centre.X, face.bottom - 1, face.z + i * 2) * CFrame.Angles(0, 0, math.rad(90)), Color3.fromRGB(130, 155, 170), Enum.Material.Neon, { Transparency = 0.55 })
		ring.Shape = Enum.PartType.Cylinder
		ring:SetAttribute("Phase", (i - 1) / 2)
	end

	local function spray(name: string, at: Vector3, rate: number, speed: number, size: number, life: number, drift: Vector3): Part
		local anchor = part(water, name, Vector3.new(1, 1, 1), CFrame.new(at) * CFrame.Angles(0, math.rad(180), 0), Color3.fromRGB(255, 255, 255), Enum.Material.SmoothPlastic, { Transparency = 1 })
		local emitter = Instance.new("ParticleEmitter")
		emitter.Name = "Spray"
		emitter.Rate = rate
		emitter.Lifetime = NumberRange.new(life * 0.6, life)
		emitter.Speed = NumberRange.new(speed * 0.45, speed)
		emitter.SpreadAngle = Vector2.new(26, 26)
		emitter.EmissionDirection = Enum.NormalId.Front
		emitter.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, size), NumberSequenceKeypoint.new(1, size * 0.2) })
		emitter.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.3), NumberSequenceKeypoint.new(1, 1) })
		emitter.Color = ColorSequence.new(Color3.fromRGB(190, 205, 215))
		emitter.LightEmission = 0.15
		emitter.Drag = 1.4
		emitter.Acceleration = drift
		emitter.Rotation = NumberRange.new(0, 360)
		emitter.RotSpeed = NumberRange.new(-40, 40)
		emitter.Parent = anchor
		return anchor
	end

	spray("LipSpray", Vector3.new(face.centre.X, face.top, face.z + 1), 55, 16, 1.8, 1.2, Vector3.new(0, -8, 6))
	spray("BaseSpray", Vector3.new(face.centre.X, face.bottom + 1, face.z + 2), 70, 26, 2.6, 1.6, Vector3.new(0, -12, 8))
	local mist = spray("Mist", Vector3.new(face.centre.X, face.bottom + 6, face.z + 10), 16, 4, 13, 7, Vector3.new(7, 1.5, 9))
	local mistEmitter = mist:FindFirstChild("Spray") :: ParticleEmitter
	mistEmitter.LightEmission = 0
	mistEmitter.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.85), NumberSequenceKeypoint.new(0.5, 0.7), NumberSequenceKeypoint.new(1, 1) })

	local soundPart = part(water, "WaterSound", Vector3.new(1, 1, 1), CFrame.new(face.centre.X, face.bottom - 2, face.z + 2), Color3.fromRGB(255, 255, 255), Enum.Material.SmoothPlastic, { Transparency = 1 })
	local sound = Instance.new("Sound")
	sound.Name = "WaterLoop"
	sound.SoundId = "rbxasset://sounds/action_swim.mp3"
	sound.Looped = true
	sound.Volume = 0 -- muted: a looped swim clip does not read as a waterfall, and uploads are not allowed
	sound.PlaybackSpeed = 0.55
	sound.RollOffMode = Enum.RollOffMode.InverseTapered
	sound.RollOffMaxDistance = 240
	sound.RollOffMinDistance = 12
	sound.Parent = soundPart
	sound:Play()

	local count = 0
	for _, d in ipairs(water:GetDescendants()) do
		if d:IsA("BasePart") then
			count += 1
		end
	end
	print(string.format("[World] waterfall parts %d", count))
end

------------------------------------------------------------------------------
-- 4. chimney smoke on the first few chimneys that arrive
------------------------------------------------------------------------------

local function buildSmoke()
	if #smokeAnchors >= 8 or #chimneys == 0 then
		return
	end
	for _, c in ipairs(chimneys) do
		if #smokeAnchors >= 8 then
			break
		end
		if c.Parent and not c:GetAttribute("SmokeBuilt") then
			c:SetAttribute("SmokeBuilt", true)
			local anchor = part(FX, "SmokeAnchor", Vector3.new(1, 1, 1), c.CFrame * CFrame.new(0, c.Size.Y / 2 + 1, 0), Color3.fromRGB(255, 255, 255), Enum.Material.SmoothPlastic, { Transparency = 1 })
			local emitter = Instance.new("ParticleEmitter")
			emitter.Name = "Smoke"
			emitter.Rate = 3
			emitter.Lifetime = NumberRange.new(3.5, 6)
			emitter.Speed = NumberRange.new(0.6, 1.6)
			emitter.SpreadAngle = Vector2.new(12, 12)
			emitter.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.2), NumberSequenceKeypoint.new(1, 4.5) })
			emitter.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.6), NumberSequenceKeypoint.new(1, 1) })
			emitter.Color = ColorSequence.new(Color3.fromRGB(214, 214, 220))
			emitter.Acceleration = Vector3.new(1.6, 1.1, 1.2)
			emitter.Drag = 0.6
			emitter.Parent = anchor
			table.insert(smokeAnchors, anchor)
		end
	end
end

------------------------------------------------------------------------------
-- the one heartbeat
------------------------------------------------------------------------------

local clock = 0
local plantCursor = 1
local lanternCursor = 1
local seamCursor = 1
local crystalCursor = 1
local slow = 0
local PLANT_BUDGET = 10
local LANTERN_BUDGET = 10
local FOAM_SPEED = 0.42
-- Pass 169: one slow tick at about 8 Hz instead of running the whole effect set every frame.
local TICK = 0.12
local tickAcc = 0

fullScan()
buildFalls()
buildSmoke()

RunService.Heartbeat:Connect(function(dt: number)
	tickAcc += dt
	if tickAcc < TICK then
		return
	end
	local step = tickAcc
	tickAcc = 0
	clock += step
	local camera = liveCamera()
	local camPos = if camera then camera.CFrame.Position else Vector3.new(0, 0, 0)

	-- Pass 169: no whole-workspace rescan on movement. DescendantAdded feeds consider() one part at a time;
	-- only the one-time falls and smoke builders retry until their source parts exist.
	if slow > 1 then
		slow = 0
		if not face then
			buildFalls()
		end
		if #smokeAnchors == 0 then
			buildSmoke()
		end
	end
	slow += step

	if face then
		local near = (camPos - face.centre).Magnitude < FALL_RANGE
		if near and water.Parent == nil then
			water.Parent = FX
		elseif not near and water.Parent ~= nil then
			water.Parent = nil
		end
		if near then
			local travel = math.max(1, face.top - face.bottom)
			for _, s in ipairs(streaks) do
				local speed = s:GetAttribute("Speed") or 60
				local t = ((clock * speed / travel) + (s:GetAttribute("Phase") or 0)) % 1
				s.CFrame = CFrame.new(s.Position.X, face.top - t * travel, face.z) * CFrame.Angles(0, 0, math.rad(t * 6))
			end
			local foam = water:FindFirstChild("Foam")
			if foam then
				for _, band in ipairs(foam:GetChildren()) do
					local t = ((clock * FOAM_SPEED) + (band:GetAttribute("Phase") or 0)) % 1
					band.Position = Vector3.new(band.Position.X, face.top - t * travel, face.z + 1.4)
					band.Transparency = 0.25 + t * 0.55
				end
			end
			for _, lane in ipairs(water:GetChildren()) do
				if lane.Name == "DarkLane" then
					local t = ((clock * 0.18) + (lane:GetAttribute("Phase") or 0)) % 1
					lane.Transparency = 0.45 + math.sin(t * math.pi) * 0.25
				end
			end
			local splash = water:FindFirstChild("Splash")
			if splash then
				for _, ring in ipairs(splash:GetChildren()) do
					local t = ((clock * 0.5) + (ring:GetAttribute("Phase") or 0)) % 1
					ring.Size = Vector3.new(8 + t * 14, 8 + t * 14, 0.4)
					ring.Transparency = 0.35 + t * 0.6
				end
			end
		end
	end

	-- Streamed-out water parts must take their wash parts with them, not leave them animated for ever.
	for i = #washQuads, 1, -1 do
		local q = washQuads[i]
		if not q.source or not q.source.Parent then
			if q.p and q.p.Parent then
				q.p:Destroy()
			end
			if q.source then
				forged[q.source] = nil
			end
			table.remove(washQuads, i)
		end
	end
	for i = #washLines, 1, -1 do
		local l = washLines[i]
		if not l.source or not l.source.Parent then
			if l.p and l.p.Parent then
				l.p:Destroy()
			end
			if l.source then
				forged[l.source] = nil
			end
			table.remove(washLines, i)
		end
	end
	for _, q in ipairs(washQuads) do
		local p = q.p
		local d = (camPos - p.Position).Magnitude
		p.Transparency = if d < 160 then 0.62 + math.sin(clock * 0.6 + q.phase) * 0.1 else 1
		p.CFrame = q.base * CFrame.new(0, 0, math.sin(clock * 0.25 + q.phase) * 0.8)
	end
	for _, l in ipairs(washLines) do
		local d = (camPos - l.p.Position).Magnitude
		l.p.Transparency = if d < 160 then 0.35 + math.abs(math.sin(clock * 0.8 + l.phase)) * 0.4 else 1
	end

	if #plants > 0 then
		for _ = 1, PLANT_BUDGET do
			local entry = plants[plantCursor]
			plantCursor = plantCursor % #plants + 1
			if entry and entry.m.Parent then
				local d = (camPos - entry.base.Position).Magnitude
				if d < PLANT_RANGE then
					local wave = math.sin(clock * 1.1 + entry.phase)
					local lean = math.sin(clock * 0.7 + entry.phase * 0.5) * entry.amp
					entry.m:PivotTo(entry.base * CFrame.Angles(lean, 0, wave * entry.amp))
				end
			end
		end
	end

	if #lanterns > 0 then
		for _ = 1, LANTERN_BUDGET do
			local entry = lanterns[lanternCursor]
			lanternCursor = lanternCursor % #lanterns + 1
			if entry and entry.light and entry.p.Parent then
				local d = (camPos - entry.p.Position).Magnitude
				if d < LANTERN_RANGE then
					local flick = 0.85 + math.sin(clock * 9 + entry.phase) * 0.12 + math.sin(clock * 23 + entry.phase * 3) * 0.06
					entry.light.Brightness = entry.base * flick
				end
			end
		end
	end

	for _, anchor in ipairs(smokeAnchors) do
		local emitter = anchor:FindFirstChild("Smoke")
		if emitter then
			emitter.Enabled = (camPos - anchor.Position).Magnitude < 220
		end
	end

	if forgeLight then
		local parent = forgeLight.Parent
		if parent then
			local d = (camPos - (parent :: any).Position).Magnitude
			forgeLight.Brightness = if d < 220 then 1.2 + math.sin(clock * 2.2) * 0.25 + math.sin(clock * 5.7) * 0.1 else 0
		end
	end

	if #seams > 0 then
		for _ = 1, 6 do
			local entry = seams[seamCursor]
			seamCursor = seamCursor % #seams + 1
			if entry and entry.m.Parent then
				local d = (camPos - entry.m:GetPivot().Position).Magnitude
				-- Pass 8 round 19: seams carry Hits, not MineNeed; a spent seam must dim its shards.
				local need = tonumber(entry.m:GetAttribute("Hits")) or tonumber(entry.m:GetAttribute("MineNeed")) or 4
				local hits = tonumber(entry.m:GetAttribute("MineStr")) or 0
				local intact = not entry.m:GetAttribute("Spent") and hits < need
				for _, shard in ipairs(entry.shards) do
					if d < SEAM_RANGE and intact then
						shard.p.Transparency = shard.base + math.sin(clock * 1.6 + entry.phase) * 0.12
					elseif d < SEAM_RANGE then
						shard.p.Transparency = 0.65
					end
				end
			end
		end
	end

	if #crystals > 0 then
		for _ = 1, 8 do
			local entry = crystals[crystalCursor]
			crystalCursor = crystalCursor % #crystals + 1
			if entry and entry.p.Parent then
				local d = (camPos - entry.p.Position).Magnitude
				if d < 150 then
					if not entry.light then
						local light = Instance.new("PointLight")
						light.Range = 10
						light.Brightness = 0.6
						light.Color = entry.p.Color
						light.Shadows = false
						light.Parent = entry.p
						entry.light = light
					end
					entry.light.Brightness = 0.45 + math.sin(clock * 1.4 + entry.phase) * 0.35
				end
			end
		end
	end

	for _, core in ipairs(cores) do
		if core.Parent then
			local near = (camPos - core.Position).Magnitude < CORE_RANGE
			if near then
				local sparkle = core:FindFirstChild("Sparkle")
				if not sparkle then
					sparkle = Instance.new("ParticleEmitter")
					sparkle.Name = "Sparkle"
					sparkle.Rate = 12
					sparkle.Lifetime = NumberRange.new(0.4, 0.9)
					sparkle.Speed = NumberRange.new(0.5, 2)
					sparkle.SpreadAngle = Vector2.new(180, 180)
					sparkle.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.5), NumberSequenceKeypoint.new(1, 0) })
					sparkle.Color = ColorSequence.new(core.Color)
					sparkle.LightEmission = 1
					sparkle.Parent = core
				end
				if not core:GetAttribute("Landing") then
					core.CFrame = CFrame.new(core.Position.X, core.Position.Y + math.sin(clock * 2.4) * 0.22, core.Position.Z) * CFrame.Angles(0, clock * 0.9, 0)
				end
			end
		end
	end
end)

task.delay(4, function()
	local count = 0
	local emitters = 0
	for _, d in ipairs(FX:GetDescendants()) do
		if d:IsA("BasePart") then
			count += 1
		elseif d:IsA("ParticleEmitter") then
			emitters += 1
		end
	end
	print(string.format("[World] effect parts %d emitters %d plants %d lanterns %d seams %d crystals %d cores %d smoke %d", count, emitters, #plants, #lanterns, #seams, #crystals, #cores, #smokeAnchors))
end)
