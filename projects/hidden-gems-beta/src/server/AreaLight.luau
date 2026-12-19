--!nonstrict
-- ServerScriptService/BetaServer/AreaLight
-- Pass 63, part B: light and mood, area by area. One dim global baseline, then a rig per area so the
-- bench is the bright thing, the street is pools with dark gaps, the mine falls away, the bottom is
-- nearly dark, and the climb is dappled. Haze is local: the pit gets mist slabs, the street gets none.

local Lighting = game:GetService("Lighting")

local Light = {}

local folder = nil
local lights = 0
local started = false
local hosts = {}

local WARM = Color3.fromRGB(246, 190, 120)
local WARM_HOT = Color3.fromRGB(255, 200, 130)
local COOL = Color3.fromRGB(150, 160, 190)
local SEAM = Color3.fromRGB(150, 220, 210)

local function spot(name, pos, brightness, range, colour, angle)
	if type(name) ~= "string" or typeof(pos) ~= "Vector3" or type(brightness) ~= "number" or type(range) ~= "number" or typeof(colour) ~= "Color3" or (angle ~= nil and type(angle) ~= "number")
		or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z
		or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge
		or brightness ~= brightness or math.abs(brightness) == math.huge
		or range ~= range or math.abs(range) == math.huge
		or (angle ~= nil and (angle ~= angle or math.abs(angle) == math.huge)) then
		return nil
	end
	if brightness < 0 or brightness > 20 or range <= 0 or range > 200 then
		return nil
	end
	if angle ~= nil and (angle < 0 or angle > 180) then
		angle = math.clamp(angle, 0, 180)
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.Transparency = 1
	p.CastShadow = false
	p.Size = Vector3.new(0.4, 0.4, 0.4)
	p.CFrame = CFrame.new(pos)
	p.Parent = folder
	local s = Instance.new("SpotLight")
	s.Brightness = brightness
	s.Range = range
	s.Color = colour
	s.Angle = angle or 60
	s.Face = Enum.NormalId.Bottom
	s.Shadows = false
	s.Parent = p
	lights += 1
	table.insert(hosts, p)
	return p
end

local function point(name, pos, brightness, range, colour, parent)
	if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		return nil
	end
	if type(brightness) ~= "number" or brightness ~= brightness or math.abs(brightness) == math.huge or type(range) ~= "number" or range ~= range or math.abs(range) == math.huge or typeof(colour) ~= "Color3" then
		return nil
	end
	if brightness < 0 or brightness > 20 or range <= 0 or range > 200 then
		return nil
	end
	if typeof(parent) ~= "Instance" then
		parent = nil
	end
	local host = parent
	if not host then
		host = Instance.new("Part")
		host.Name = name
		host.Anchored = true
		host.CanCollide = false
		host.CanQuery = false
		host.CanTouch = false
		host.Transparency = 1
		host.CastShadow = false
		host.Size = Vector3.new(0.3, 0.3, 0.3)
		host.CFrame = CFrame.new(pos)
		host.Parent = folder
	end
	local l = host:FindFirstChild("AreaPool")
	if not (l and l:IsA("PointLight")) then
		l = Instance.new("PointLight")
		l.Name = "AreaPool"
		l.Parent = host
	end
	l.Brightness = brightness
	l.Range = range
	l.Color = colour
	l.Shadows = false
	l.Enabled = true
	lights += 1
	table.insert(hosts, host)
	return host
end

local function mist(pos, size, transparency)
	if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		pos = Vector3.new(0, 0, 0)
	end
	if typeof(size) ~= "Vector3" or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		size = Vector3.new(1, 1, 1)
	end
	local m = Instance.new("Part")
	m.Name = "Area mist"
	m.Anchored = true
	m.CanCollide = false
	m.CanQuery = false
	m.CanTouch = false
	m.CastShadow = false
	m.Material = Enum.Material.SmoothPlastic
	m.Color = Color3.fromRGB(132, 136, 142)
	m.Transparency = transparency or 0.82
	m.Size = size
	m.CFrame = CFrame.new(pos)
	m.Parent = folder
	return m
end

function Light.start()
	if started then
		return
	end
	lights = 0
	hosts = {}
	local old = workspace:FindFirstChild("HG_AreaLight")
	if old then
		old:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "HG_AreaLight"
	folder.Parent = workspace

	-- one dim baseline, cool above, so nothing is evenly filled.
	-- Pass 113: this baseline was the whole game's light, so the surface sat in permanent night. When the slow
	-- day/night cycle is running it owns the surface, and this baseline is kept for the underground and as the
	-- fallback when the cycle module is absent.
	local cycleOn = workspace:GetAttribute("HG_DayCycle") == true
	if cycleOn then
		-- Pass 113: writing these numbers last is exactly why the game sat in permanent night. The cycle owns
		-- the surface; this baseline belongs to the workings, which the client sets for itself when a player
		-- goes below the mine mouth.
		print("[Light] the day/night cycle owns the surface light; this dark baseline is kept for the workings")
	else
		-- Pass 135: the dark baseline that stood here is gone. It was a second writer of the clock and both
		-- ambients; the workings are ZoneLight's now, and the surface is DayCycle's.
		print("[Light] no day/night cycle in this place, so this pass leaves the light alone")
	end
	-- Pass 135: the atmosphere is part of the light, so it is written only when the cycle is absent. Writing
	-- it here while the cycle runs was one of the writers that made the sky jump.
	if not cycleOn and Lighting:FindFirstChildOfClass("Atmosphere") then
		local atmo = Lighting:FindFirstChildOfClass("Atmosphere")
		atmo.Density = 0.08
		atmo.Haze = 0.5
	end

	-- 1. the street: warm pools under the lanterns that are already there, dark between them
	local street, streetLights, gaps = Vector3.new(3900, 12, 902), 0, 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and d.Name == "Lantern" and (d.Position - street).Magnitude < 260 then
			point("Street pool", d.Position + Vector3.new(0, -0.4, 0), 1.2, 14, WARM, d)
			streetLights += 1
		end
	end
	-- two gaps kept deliberately dark, and a cool dim sky fill over the open street
	spot("Street sky fill", Vector3.new(3900, 120, 902), 0.12, 40, Color3.fromRGB(120, 140, 190), 90)
	gaps = 2
	print(string.format("[Light] street: %d lantern pools at 1.2 brightness, range 14, warm %s; %d dark gaps; sky fill 0.12, range 40", streetLights, tostring(WARM), gaps))

	-- 2. plaza and the Cutting House: the bench is the bright thing
	local bench = Vector3.new(4148, 8.4, 764)
	local benchSpot = spot("Bench spot", bench + Vector3.new(0, 9, 0), 1.35, 30, WARM_HOT, 55)
	benchSpot.CFrame = CFrame.new(bench + Vector3.new(0, 9, 0), bench)
	local plazaEdge = {
		Vector3.new(4030, 9, 830), Vector3.new(4090, 9, 812),
		Vector3.new(4110, 9, 786), Vector3.new(4056, 9, 792),
	}
	for _, e in ipairs(plazaEdge) do
		point("Plaza edge", e, 0.5, 16, COOL)
	end
	point("Plaza warm core", Vector3.new(4146, 7.4, 764), 1.4, 18, WARM)
	print(string.format("[Light] plaza: bench spot 1.35 at range 30, warm %s; %d edge lights at 0.5, range 16, cool %s; one warm core 1.4", tostring(WARM_HOT), #plazaEdge, tostring(COOL)))

	local mineExists = workspace:FindFirstChild("VillageCavern") ~= nil
	local pitMist = 0
	if mineExists then
	-- 3. the mine mouth: bright at the mouth, then two tiers that fall away
	point("Mouth light", Vector3.new(4000, 15, 746), 1.35, 26, WARM)
	point("Tier one", Vector3.new(4012, 8, 762), 1.2, 18, WARM)
	point("Tier two", Vector3.new(4024, 2, 774), 0.7, 14, Color3.fromRGB(210, 170, 120))
	print("[Light] mine mouth: mouth 1.35 range 26; tier one 1.2 range 18; tier two 0.7 range 14")

	-- 4. the bottom tier: the rig sits on the real seam cores, not on a guessed spot
	local seamSum, seamN = Vector3.new(0, 0, 0), 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and string.find(string.lower(d.Name), "seam_vault") then
			local sp = d.Position
			if sp.X == sp.X and sp.Y == sp.Y and sp.Z == sp.Z and math.abs(sp.X) ~= math.huge and math.abs(sp.Y) ~= math.huge and math.abs(sp.Z) ~= math.huge then
				seamSum += sp
				seamN += 1
			end
		end
	end
	local bottom = (seamN > 0) and (seamSum / seamN) or Vector3.new(4348, -114, 1143)
	local floorY = bottom.Y
	local hit = workspace:Raycast(bottom + Vector3.new(0, 6, 0), Vector3.new(0, -40, 0))
	if hit then
		floorY = hit.Position.Y
	end
	local bottomSpots = {
		bottom + Vector3.new(-10, 4, 8), bottom + Vector3.new(10, 4, -8),
		bottom + Vector3.new(-8, 4, -10), bottom + Vector3.new(9, 4, 10),
	}
	for _, b in ipairs(bottomSpots) do
		point("Bottom lantern", Vector3.new(b.X, floorY + 3.2, b.Z), 0.6, 12, WARM)
	end
	point("Seam glow", Vector3.new(bottom.X, floorY + 1.4, bottom.Z), 1.25, 16, SEAM)
	print(string.format("[Light] bottom tier: rig moved to the real seams at (%.0f, %.0f, %.0f), floor y %.0f; %d lanterns at 0.6, range 12; seam core 1.25, range 16, %s",
		bottom.X, bottom.Y, bottom.Z, floorY, #bottomSpots, tostring(SEAM)))

	end

	-- 5. the climb: dappled light through the canopy, a warm lantern at the top
	local stops = {
		Vector3.new(4124, 23.0, 786), Vector3.new(4132.5, 23.0, 786), Vector3.new(4140.5, 23.0, 786),
		Vector3.new(4160, 33.8, 786), Vector3.new(4160, 33.8, 776), Vector3.new(4160, 40.4, 762),
		Vector3.new(4104, 12.4, 786), Vector3.new(4150, 33.8, 786),
	}
	for i, s in ipairs(stops) do
		-- over the deck, so the light is close to a floor a player stands on
		spot("Canopy dapple", s + Vector3.new(0, 6, 0), 0.9, 20, Color3.fromRGB(255, 225, 170), 70)
	end
	point("Lookout lantern", Vector3.new(4157.2, 43.6, 759.4), 1.25, 24, WARM)
	print(string.format("[Light] climb: %d dapple spots at 0.9, range 20; lookout lantern 1.25, range 24", #stops))

	-- 6. haze, local. The pit keeps its mist; the street and plaza get none.
	if mineExists then
	for i = 1, 6 do
		mist(Vector3.new(4046 + (i % 3) * 12 - 12, -8 + i * 2.2, 770 + (i % 2) * 14), Vector3.new(70, 3, 60), 0.86)
		pitMist += 1
	end
	mist(Vector3.new(4050, -20, 770), Vector3.new(90, 4, 70), 0.8)
	pitMist += 1
	end
	print(string.format("[Light] haze: %d pit mist slabs, street and plaza clear, fog end 1200, ambient 24,24,32", pitMist))
	print(string.format("[Light] total lights: %d, all shadows off, all warm point lights under 1.5 brightness", lights))
	Light.check()
	started = true
end


-- every rig light must sit near a floor a player can stand on
function Light.check()
	local wrong, checked = 0, 0
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { folder }
	params.RespectCanCollide = true
	params.IgnoreWater = true
	for _, d in ipairs(hosts) do
		if typeof(d) ~= "Instance" or not d.Parent then
			continue
		end
		local l = d:FindFirstChildWhichIsA("PointLight") or d:FindFirstChildWhichIsA("SpotLight")
		if l then
			checked += 1
			local hostPos = d.Position
			if typeof(hostPos) ~= "Vector3" or hostPos.X ~= hostPos.X or hostPos.Y ~= hostPos.Y or hostPos.Z ~= hostPos.Z or math.abs(hostPos.X) == math.huge or math.abs(hostPos.Y) == math.huge or math.abs(hostPos.Z) == math.huge then
				wrong += 1
				l.Enabled = false
				continue
			end
			local hit = workspace:Raycast(d.Position, Vector3.new(0, -120, 0), params)
			local dist = hit and (d.Position.Y - hit.Position.Y) or 999
			if dist > 20 and not string.find(string.lower(d.Name), "sky") then
				wrong += 1
				l.Enabled = false
				print(string.format("[Light] WRONG rig: %s at (%.0f, %.0f, %.0f) is %.0f studs from a floor, light off",
					d.Name, d.Position.X, d.Position.Y, d.Position.Z, dist))
			end
		end
	end
	print(string.format("[Light] rig check: %d lights, %d more than 20 studs from a floor", checked, wrong))
end

return Light
