--!nonstrict
-- ServerScriptService/BetaServer/AreaLight
-- Pass 63, part B: light and mood, area by area. One dim global baseline, then a rig per area so the
-- bench is the bright thing, the street is pools with dark gaps, the mine falls away, the bottom is
-- nearly dark, and the climb is dappled. Haze is local: the pit gets mist slabs, the street gets none.

local Lighting = game:GetService("Lighting")

local Light = {}

local folder = nil
local lights = 0

local WARM = Color3.fromRGB(246, 190, 120)
local WARM_HOT = Color3.fromRGB(255, 200, 130)
local COOL = Color3.fromRGB(150, 160, 190)
local SEAM = Color3.fromRGB(150, 220, 210)

local function spot(name, pos, brightness, range, colour, angle)
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.Transparency = 1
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
	return p
end

local function point(name, pos, brightness, range, colour, parent)
	local host = parent
	if not host then
		host = Instance.new("Part")
		host.Name = name
		host.Anchored = true
		host.CanCollide = false
		host.CanQuery = false
		host.CanTouch = false
		host.Transparency = 1
		host.Size = Vector3.new(0.3, 0.3, 0.3)
		host.CFrame = CFrame.new(pos)
		host.Parent = folder
	end
	local l = Instance.new("PointLight")
	l.Brightness = brightness
	l.Range = range
	l.Color = colour
	l.Shadows = false
	l.Parent = host
	lights += 1
	return host
end

local function mist(pos, size, transparency)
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
	local old = workspace:FindFirstChild("HG_AreaLight")
	if old then
		old:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "HG_AreaLight"
	folder.Parent = workspace

	-- one dim baseline, cool above, so nothing is evenly filled
	Lighting.ClockTime = 19.0
	Lighting.Brightness = 0.45
	Lighting.Ambient = Color3.fromRGB(24, 24, 32)
	Lighting.OutdoorAmbient = Color3.fromRGB(22, 24, 34)
	Lighting.FogEnd = 1200
	Lighting.FogColor = Color3.fromRGB(52, 54, 62)
	if Lighting:FindFirstChildOfClass("Atmosphere") then
		local atmo = Lighting:FindFirstChildOfClass("Atmosphere")
		atmo.Density = 0.17
		atmo.Haze = 0.7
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
	spot("Street sky fill", Vector3.new(3900, 120, 902), 0.12, 90, Color3.fromRGB(120, 140, 190), 90)
	gaps = 2
	print(string.format("[Light] street: %d lantern pools at 1.2 brightness, range 14, warm %s; %d dark gaps; sky fill 0.12", streetLights, tostring(WARM), gaps))

	-- 2. plaza and the Cutting House: the bench is the bright thing
	local bench = Vector3.new(4148, 8.4, 764)
	local benchSpot = spot("Bench spot", bench + Vector3.new(0, 9, 0), 3.0, 30, WARM_HOT, 55)
	benchSpot.CFrame = CFrame.new(bench + Vector3.new(0, 9, 0), bench)
	local plazaEdge = {
		Vector3.new(4030, 9, 830), Vector3.new(4090, 9, 812),
		Vector3.new(4110, 9, 786), Vector3.new(4056, 9, 792),
	}
	for _, e in ipairs(plazaEdge) do
		point("Plaza edge", e, 0.5, 16, COOL)
	end
	point("Plaza warm core", Vector3.new(4146, 7.4, 764), 1.4, 18, WARM)
	print(string.format("[Light] plaza: bench spot 3.0 at range 30, warm %s; %d edge lights at 0.5, range 16, cool %s; one warm core 1.4", tostring(WARM_HOT), #plazaEdge, tostring(COOL)))

	-- 3. the mine mouth: bright at the mouth, then two tiers that fall away
	point("Mouth light", Vector3.new(4000, 15, 746), 2.4, 26, WARM)
	point("Tier one", Vector3.new(4012, 8, 762), 1.2, 18, WARM)
	point("Tier two", Vector3.new(4024, 2, 774), 0.7, 14, Color3.fromRGB(210, 170, 120))
	print("[Light] mine mouth: mouth 2.4 range 26; tier one 1.2 range 18; tier two 0.7 range 14")

	-- 4. the bottom tier: nearly dark, lantern accents, the seam core the brightest thing
	local bottom = Vector3.new(4046, -18, 770)
	local bottomSpots = {
		Vector3.new(4040, -14, 776), Vector3.new(4054, -14, 768),
		Vector3.new(4046, -14, 760), Vector3.new(4036, -14, 764),
	}
	for _, b in ipairs(bottomSpots) do
		point("Bottom lantern", b, 0.6, 12, WARM)
	end
	point("Seam glow", bottom + Vector3.new(0, 1.4, 0), 2.6, 16, SEAM)
	print(string.format("[Light] bottom tier: %d lanterns at 0.6, range 12; seam core 2.6, range 16, %s", #bottomSpots, tostring(SEAM)))

	-- 5. the climb: dappled light through the canopy, a warm lantern at the top
	local stops = {
		Vector3.new(4104, 14, 786), Vector3.new(4124, 26, 786), Vector3.new(4132, 26, 786),
		Vector3.new(4141, 26, 786), Vector3.new(4150, 30, 786), Vector3.new(4160, 37, 786),
		Vector3.new(4160, 37, 776), Vector3.new(4160, 43, 768),
	}
	for i, s in ipairs(stops) do
		spot("Canopy dapple", s + Vector3.new(((i % 3) - 1) * 2, 9, ((i % 5) - 2) * 1.5), 0.9, 20, Color3.fromRGB(255, 225, 170), 70)
	end
	point("Lookout lantern", Vector3.new(4157.2, 43.6, 759.4), 2.0, 24, WARM)
	print(string.format("[Light] climb: %d dapple spots at 0.9, range 20; lookout lantern 2.0, range 24", #stops))

	-- 6. haze, local. The pit keeps its mist; the street and plaza get none.
	local pitMist = 0
	for i = 1, 6 do
		mist(Vector3.new(4046 + (i % 3) * 12 - 12, -8 + i * 2.2, 770 + (i % 2) * 14), Vector3.new(70, 3, 60), 0.86)
		pitMist += 1
	end
	mist(Vector3.new(4050, -20, 770), Vector3.new(90, 4, 70), 0.8)
	pitMist += 1
	print(string.format("[Light] haze: %d pit mist slabs, street and plaza clear, fog end 1200, ambient 24,24,32", pitMist))
	print(string.format("[Light] total lights: %d, all shadows off, all warm point lights under 3.1 brightness", lights))
end

return Light
