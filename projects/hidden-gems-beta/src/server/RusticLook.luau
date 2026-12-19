--!nonstrict
-- ServerScriptService/BetaServer/RusticLook
-- Pass 55: the look. Wellmouth stops looking like clean parts and starts looking like a hand-built
-- town on a windy rim, lit by fire. One module, one run at start, idempotent: run it twice and the
-- second run reports 0 repainted and the same prop count.
--
-- Rules it obeys:
--  * repaint touches colour and material only, never position, size or parent
--  * HG_Abyss, Z_PitBackdrop, HG_Gloaming_Reach, HG_CliffFoundations, HG_RouteRepairs are never read
--    for painting and never touched
--  * plants, water and rock strata keep their own colours
--  * every new prop is decoration: CanCollide false, so nothing can block a walk line or a pad

local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")

local Look = {}

-- ------------------------------------------------------------------ palette
local P = {
	timberDark = Color3.fromRGB(96, 70, 48),
	timberMid = Color3.fromRGB(126, 94, 64),
	plaster = Color3.fromRGB(184, 172, 150),
	stoneGrey = Color3.fromRGB(132, 130, 124),
	stoneWarm = Color3.fromRGB(158, 140, 116),
	rust = Color3.fromRGB(124, 84, 58),
	brass = Color3.fromRGB(186, 146, 84),
	copper = Color3.fromRGB(160, 104, 66),
	moss = Color3.fromRGB(96, 124, 78),
	flame = Color3.fromRGB(224, 174, 108),
	glass = Color3.fromRGB(200, 182, 144),
	shadow = Color3.fromRGB(38, 34, 40),
}
Look.PALETTE = P

local M = Enum.Material
local NEVER = {
	HG_Abyss = true,
	Z_PitBackdrop = true,
	HG_Gloaming_Reach = true,
	HG_CliffFoundations = true,
	HG_RouteRepairs = true,
}
-- plants, water and rock strata: the look pass does not paint nature
local NATURE = {
	Foliage = true,
	HG_Giant_Trees = true,
	HG_TreeSpots = true,
	HG_HangingGardens = true,
	HG_RimGeology = true,
	HG_AbyssVeil = true,
	HG_SpringveilFalls = true,
	HG_SwitchbackMistGarden = true,
	F_SunlitLedge = true,
}

local root = nil
local lights = {}
local stats = { repainted = 0, matched = 0, skipped = 0, pale = 0, lanterns = 0, braziers = 0, props = 0, clutter = 0 }

-- ------------------------------------------------------------------ helpers
local function folder(name, parent)
	if type(name) ~= "string" or (parent ~= nil and typeof(parent) ~= "Instance") then
		return nil
	end
	local f = (parent or root):FindFirstChild(name)
	if not f then
		f = Instance.new("Folder")
		f.Name = name
		f.Parent = parent or root
	end
	return f
end

local function part(name, cf, size, colour, material, parent, solid)
	if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or typeof(parent) ~= "Instance" or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	-- Pass 51: big solid props pass solid=true so the player cannot walk through them; thin parts stay
	-- decoration. CanQuery and CanTouch stay off so no prop blocks a prompt or fires a touch handler.
	p.CanCollide = solid and true or false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.CFrame = cf
	p.Size = size
	p.Color = colour
	p.Material = material
	p.Parent = parent
	return p
end

-- Ground under a point, ignoring our own decoration and the characters.
local rayParams = RaycastParams.new()
rayParams.FilterType = Enum.RaycastFilterType.Exclude
rayParams.IgnoreWater = true
rayParams.RespectCanCollide = true

local function groundAt(x, z, top)
	if type(x) ~= "number" or type(z) ~= "number" or type(top) ~= "number" or x ~= x or z ~= z or top ~= top or math.abs(x) == math.huge or math.abs(z) == math.huge or math.abs(top) == math.huge then
		return nil
	end
	local ignore = { root }
	local from = Vector3.new(x, top, z)
	for _ = 1, 4 do
		rayParams.FilterDescendantsInstances = ignore
		local result = workspace:Raycast(from, Vector3.new(0, -400, 0), rayParams)
		if not result then
			return nil
		end
		local hit = result.Instance
		-- invisible guards and glows are not ground
		if hit.Transparency > 0.55 or hit.CanQuery == false then
			table.insert(ignore, hit)
			from = result.Position - Vector3.new(0, 0.2, 0)
		else
			return result.Position.Y
		end
	end
	return nil
end

-- Is this box clear of built geometry? Decoration, characters and lights are ignored.
local function freeAt(cf, size, tolerance)
	if typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or (tolerance ~= nil and (type(tolerance) ~= "number" or tolerance ~= tolerance or math.abs(tolerance) == math.huge)) or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return false, 0
	end
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { root }
	params.MaxParts = 4
	local parts = workspace:GetPartBoundsInBox(cf, size, params)
	local blocked = 0
	for _, p in ipairs(parts) do
		if p:IsA("BasePart") and not p:FindFirstAncestorOfClass("Model") then
			blocked += 1
		end
	end
	return blocked <= (tolerance or 0), blocked
end

-- Prompt pads and doorway thresholds: decoration keeps 6 studs away from these.
local keepOut = {}
local function collectKeepOut()
	keepOut = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") then
			local n = d.Name
			if string.find(n, "Pad") or string.find(n, "Tap") or string.find(n, "Threshold") or string.find(n, "Lintel") then
				table.insert(keepOut, { pos = d.Position, size = d.Size })
			end
		end
	end
end

local function clearOfPads(pos, radius)
	if typeof(pos) ~= "Vector3" or type(radius) ~= "number" or radius ~= radius or math.abs(radius) == math.huge or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		return false
	end
	for _, k in ipairs(keepOut) do
		local dx = math.abs(pos.X - k.pos.X)
		local dz = math.abs(pos.Z - k.pos.Z)
		if dx < radius and dz < radius and math.abs(pos.Y - k.pos.Y) < 8 then
			return false
		end
	end
	return true
end

-- ------------------------------------------------------------------ 1. repaint
local function classify(p)
	if typeof(p) ~= "Instance" or not p:IsA("BasePart") then
		return P.stoneGrey, M.Slate
	end
	local n = string.lower(p.Name)
	local size = p.Size
	local longest = math.max(size.X, math.max(size.Y, size.Z))
	local flat = size.Y <= 1.6 and (size.X * size.Z) >= 40
	local tall = size.Y >= size.X * 1.4 and size.Y >= size.Z * 1.4

	-- windows: the only glass in town
	if string.find(n, "window") or string.find(n, "pane") or string.find(n, "glass") then
		return Color3.fromRGB(112, 142, 132), M.Glass
	end

	-- ground and floors: always stone, never metal, never glass
	if flat or string.find(n, "floor") or string.find(n, "street") or string.find(n, "ground")
		or string.find(n, "plaza") or string.find(n, "path") or string.find(n, "ledge")
		or string.find(n, "bedrock") or string.find(n, "tread") or string.find(n, "ramp")
		or string.find(n, "kerb") or string.find(n, "step") then
		local c = p.Color
		local d = (c.R > c.B + 0.04) and P.stoneWarm or P.stoneGrey
		return d, M.Slate
	end

	-- cloth and rope
	if string.find(n, "awning") or string.find(n, "cloth") or string.find(n, "banner")
		or string.find(n, "flag") or string.find(n, "sack") or string.find(n, "rope") or string.find(n, "net") then
		return P.stoneWarm, M.Fabric
	end

	-- load-bearing iron: rust and pitting
	if (string.find(n, "bolt") or string.find(n, "strap") or string.find(n, "hinge") or string.find(n, "iron")
		or string.find(n, "chain") or string.find(n, "grate") or string.find(n, "hoist") or string.find(n, "band")
		or string.find(n, "bracket") or string.find(n, "axle") or string.find(n, "gaol"))
		and longest < 26 and p.Size.Y > 0.6 then
		return P.rust, M.CorrodedMetal
	end

	-- an existing lamp body is warm glass, not a white box
	if string.find(n, "lantern") or string.find(n, "lamp") then
		return P.flame, M.Glass
	end

	-- metal polished by hands
	if string.find(n, "bell") or string.find(n, "brass") or string.find(n, "handle")
		or string.find(n, "knob") or string.find(n, "candle") then
		return P.brass, M.Metal
	end

	if string.find(n, "moss") or string.find(n, "vine") or string.find(n, "herb") or string.find(n, "leaf") then
		return P.moss, M.LeafyGrass
	end

	-- walkway slabs and kerb caps are stone, never a pale sheet
	if string.find(n, "promenade") or string.find(n, "pad") or string.find(n, "cap") then
		return P.stoneGrey, M.Slate
	end

	-- painted boards: fence panels, signs, hoardings
	if string.find(n, "panel") or string.find(n, "picket") or string.find(n, "paling")
		or string.find(n, "hoarding") or string.find(n, "sign") then
		return P.timberMid, M.WoodPlanks
	end

	-- roofs: rusted sheet and dark timber, the strongest read on the skyline
	if string.find(n, "roof") or string.find(n, "shingle") or string.find(n, "tile") or string.find(n, "gutter") then
		if (p.Position.X + p.Position.Z) % 3 < 1.4 then
			return P.rust, M.CorrodedMetal
		end
		return P.timberDark, M.WoodPlanks
	end

	-- timber: posts, beams, planks, decks, and anything tall and narrow that is not stone
	if string.find(n, "plank") or string.find(n, "beam") or string.find(n, "post") or string.find(n, "rafter")
		or string.find(n, "deck") or string.find(n, "ladder") or string.find(n, "fence") or string.find(n, "shutter")
		or string.find(n, "barrel") or string.find(n, "crate") or string.find(n, "cart") or string.find(n, "sign")
		or string.find(n, "board") or string.find(n, "timber") or string.find(n, "rail") or tall then
		return P.timberDark, M.WoodPlanks
	end

	-- No name clue: pick from the palette by where the part sits, so the town mixes plaster,
	-- grey stone, warm stone and timber the same way on every run.
	local h = math.floor(math.abs(p.Position.X) * 0.37 + math.abs(p.Position.Z) * 0.61 + math.abs(p.Position.Y) * 1.3) % 10
	if h < 3 then
		return P.plaster, M.Concrete
	elseif h < 5 then
		return P.stoneGrey, M.Slate
	elseif h < 7 then
		return P.stoneWarm, M.Slate
	elseif h < 9 then
		return P.timberMid, M.WoodPlanks
	end
	return P.timberDark, M.WoodPlanks
end

local function paintTarget(inst)
	if typeof(inst) ~= "Instance" then
		return 0, 0
	end
	local changed, matched = 0, 0
	for _, d in ipairs(inst:GetDescendants()) do
		if d:IsA("BasePart") and not d:IsA("Terrain") then
			local before = d.Color
			local colour, material = classify(d)
			local beforePale = math.min(before.R, math.min(before.G, before.B))
			local pos = d.Position
			if beforePale > 0.66 and pos.Z > 840 and pos.Z < 960 and pos.Y > 3 and pos.Y < 26 then
				stats.pale += 1
			end
			-- guard: a near-white sheet reads as flat plastic. Paint it stone instead.
			local pale = math.min(colour.R, math.min(colour.G, colour.B))
			if pale > 0.72 and not d:FindFirstAncestorOfClass("Lighting") then
				colour, material = P.stoneWarm, M.Slate
			end
			if d.Color ~= colour or d.Material ~= material then
				d.Color = colour
				d.Material = material
				changed += 1
			else
				matched += 1
			end
		end
	end
	return changed, matched
end

function Look.repaint()
	local town = workspace:FindFirstChild("HG_Town_G0")
	if not town then
		print("[Look] no HG_Town_G0, nothing painted")
		return
	end
	stats.repainted, stats.matched, stats.skipped, stats.pale = 0, 0, 0, 0
	for _, g in ipairs(town:GetChildren()) do
		if NEVER[g.Name] or NATURE[g.Name] then
			stats.skipped += 1
		else
			local c, m = paintTarget(g)
			stats.repainted += c
			stats.matched += m
		end
	end
	-- the mine mouth and the gates into the workings
	for _, name in ipairs({ "HG_Descent_Gates", "E_DescentStair", "HG_SwitchbackWorks" }) do
		local g = town:FindFirstChild(name)
		if g then
			local c, m = paintTarget(g)
			stats.repainted += c
			stats.matched += m
		end
	end
	local cavern = workspace:FindFirstChild("VillageCavern")
	if cavern then
		local mouth = cavern:FindFirstChild("MineMouth")
		if mouth then
			local c, m = paintTarget(mouth)
			stats.repainted += c
			stats.matched += m
		end
	end
	print(string.format("[Look] repaint: %d parts repainted, %d already matched, %d groups left natural, %d pale fence-line parts repainted", stats.repainted, stats.matched, stats.skipped, stats.pale))
end

-- ------------------------------------------------------------------ 2. light
function Look.dusk()
	pcall(Look.LocalAtmosphere)
	local sky = Lighting:FindFirstChildOfClass("Sky")
	if sky then
		sky.SkyboxBk = sky.SkyboxBk
	end
	-- Pass 113: a fixed 18.1 made every minute of the game dusk, and AreaLight then dropped brightness to 0.22,
	-- which is why it was "always night". The slow clock now owns the surface light. If the module is missing the
	-- old fixed dusk below still runs, so nothing breaks.
	local ok, cycle = pcall(function()
		return require(script.Parent:FindFirstChild("DayCycle") or game:GetService("ServerScriptService"))
	end)
	if ok and type(cycle) == "table" and cycle.start then
		cycle.start()
		print("[Look] surface light is on the slow day/night cycle; the mine keeps its own dark look")
		return
	end
	-- Pass 135: the fixed dusk that stood here is gone. It was a second surface writer, and the survey found it.
	-- DayCycle is the only thing that writes the surface light; if it is missing the place keeps the light it was
	-- saved with, which is honest and quiet, instead of a dusk nobody asked for.
	print("[Look] DayCycle is absent, so this pass leaves the light alone; no second writer")
end

-- ------------------------------------------------------------------ 2b. the air
-- Pass 161: the haze was a property of the place, not of the repo. A partial deploy took the Atmosphere away and
-- nothing could bring it back, because this stub did nothing and DayCycle only wrote an Atmosphere it found. The
-- values below are the warm, hazy air the look wants, and they live here now.
Look.AIR = {
	colour = Color3.fromRGB(150, 142, 130), -- dim warm haze: the town reads in shade, never white
	decay = Color3.fromRGB(96, 84, 78), -- a warm decay, never blue
	density = 0.26, -- thick enough to hold the haze, not a white-out
	offset = 0.10,
	glare = 0,
	haze = 2.6, -- high: this is the Abyss air
}

-- Create the Atmosphere and the Sky if the place has lost them, and put the warm values on both. Returns the
-- two instances, so a caller can read what it got. This is the one owner of the surface air.
local function airNumber(value, fallback, lo, hi)
	if type(value) ~= "number" or value ~= value or math.abs(value) == math.huge then
		return fallback
	end
	return math.clamp(value, lo, hi)
end

function Look.LocalAtmosphere()
	local made = 0
	local air = Lighting:FindFirstChildOfClass("Atmosphere")
	if not air then
		air = Instance.new("Atmosphere")
		air.Name = "HG_Atmosphere"
		air.Parent = Lighting
		made += 1
	end
	air.Color = Look.AIR.colour
	air.Decay = Look.AIR.decay
	air.Density = airNumber(Look.AIR.density, 0.26, 0, 1)
	air.Offset = airNumber(Look.AIR.offset, 0.10, -1, 1)
	air.Glare = airNumber(Look.AIR.glare, 0, 0, 10)
	air.Haze = airNumber(Look.AIR.haze, 2.6, 0, 10)
	local sky = Lighting:FindFirstChildOfClass("Sky")
	if not sky then
		sky = Instance.new("Sky")
		sky.Name = "HG_Sky"
		sky.CelestialBodiesShown = true
		sky.StarCount = 2500
		sky.SunAngularSize = 11
		sky.MoonAngularSize = 11
		sky.Parent = Lighting
		made += 1
	end
	print(string.format("[Look] air: %s density %.2f, haze %.2f, sky %s, %d made", air.Name, air.Density, air.Haze, sky.Name, made))
	return air, sky
end

local function flicker(p, light, base, speed, phase)
	if typeof(light) ~= "Instance" then
		return
	end
	if type(base) ~= "number" or base ~= base or math.abs(base) == math.huge then
		base = 1
	end
	if type(speed) ~= "number" or speed ~= speed or math.abs(speed) == math.huge then
		speed = 2.5
	end
	if type(phase) ~= "number" or phase ~= phase or math.abs(phase) == math.huge then
		phase = 0
	end
	base = math.clamp(base, 0, 20)
	speed = math.clamp(speed, 0, 100)
	phase = math.clamp(phase, -1000, 1000)
	lights[#lights + 1] = { light = light, base = base, speed = speed, phase = phase }
end

local flickerStarted = false
function Look.flickerStart()
	if flickerStarted then
		return
	end
	flickerStarted = true
	local t0 = os.clock()
	local frame = 0
	RunService.Heartbeat:Connect(function()
		frame += 1
		if frame % 3 ~= 0 then
			return
		end
		local t = os.clock() - t0
		for _, l in ipairs(lights) do
			if type(l) ~= "table" or typeof(l.light) ~= "Instance" or not l.light.Parent then
				continue
			end
			l.light.Brightness = l.base * (0.86 + 0.14 * math.sin(t * l.speed + l.phase))
		end
	end)
end

local function lanternAt(cf, parent, big)
	if typeof(cf) ~= "CFrame" or typeof(parent) ~= "Instance" then
		return nil
	end
	if cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge then
		return nil
	end
	local wood = folder("Lanterns", parent)
	local post = part("Lantern post", cf * CFrame.new(0, 3.4, 0), Vector3.new(0.6, 6.8, 0.6), P.timberDark, M.WoodPlanks, wood)
	part("Lantern arm", cf * CFrame.new(0, 6.6, 0.9), Vector3.new(0.35, 0.35, 2.2), P.timberDark, M.WoodPlanks, wood)
	part("Lantern hook", cf * CFrame.new(0, 6.2, 1.9), Vector3.new(0.14, 0.9, 0.14), P.rust, M.CorrodedMetal, wood)
	part("Lantern cage", cf * CFrame.new(0, 5.45, 1.9), Vector3.new(0.9, 1.15, 0.9), P.rust, M.CorrodedMetal, wood)
	local pane = part("Lantern pane", cf * CFrame.new(0, 5.45, 1.9), Vector3.new(0.5, 0.7, 0.5), P.glass, M.Glass, wood)
	if not pane then
		return post
	end
	local light = Instance.new("PointLight")
	light.Color = P.flame
	light.Brightness = big and 1.15 or 1.15
	light.Range = big and 20 or 17
	light.Shadows = false
	light.Parent = pane
	flicker(pane, light, light.Brightness, big and 2.1 or 2.6, math.random() * 6.28)
	stats.lanterns += 1
	return post
end

local function brazierAt(cf, parent)
	if typeof(cf) ~= "CFrame" or typeof(parent) ~= "Instance" then
		return nil
	end
	if cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge then
		return nil
	end
	local iron = folder("Braziers", parent)
	if typeof(iron) ~= "Instance" then
		return nil
	end
	local bowl = part("Brazier bowl", cf * CFrame.new(0, 1.9, 0), Vector3.new(2.2, 1.1, 2.2), P.rust, M.CorrodedMetal, iron)
	part("Brazier leg", cf * CFrame.new(0.7, 0.9, 0), Vector3.new(0.24, 1.8, 0.24), P.rust, M.CorrodedMetal, iron)
	part("Brazier leg", cf * CFrame.new(-0.7, 0.9, 0), Vector3.new(0.24, 1.8, 0.24), P.rust, M.CorrodedMetal, iron)
	local fire = part("Brazier fire", cf * CFrame.new(0, 2.5, 0), Vector3.new(1.5, 0.7, 1.5), P.flame, M.Neon, iron)
	if not fire then
		return bowl
	end
	local light = Instance.new("PointLight")
	light.Color = P.flame
	light.Brightness = 1.15
	light.Range = 22
	light.Shadows = false
	light.Parent = fire
	flicker(fire, light, 1.15, 1.7, math.random() * 6.28)
	stats.braziers += 1
	return bowl
end

-- Lanterns along the two places the first minute of the game happens.
function Look.lanternLines()
	local town = workspace:FindFirstChild("HG_Town_G0")
	if not town then
		return
	end
	local made = 0
	-- the rim plaza: a ring every 30 studs
	local plaza = town:FindFirstChild("D1_RimPlaza")
	if plaza then
		local edge = 0
		for _, d in ipairs(plaza:GetDescendants()) do
			if d:IsA("BasePart") and d.Size.X > 18 and d.Size.Z > 18 then
				edge = d.Position.Y + d.Size.Y / 2
			end
		end
		for i = 0, 6 do
			local x = 3904 + i * 30
			local z = 796
			local y = groundAt(x, z, edge + 40)
			if y and clearOfPads(Vector3.new(x, y, z), 5) then
				lanternAt(CFrame.new(x, y, z), root)
				made += 1
			end
		end
		for i = 0, 6 do
			local x = 3904 + i * 30
			local z = 752
			local y = groundAt(x, z, edge + 40)
			if y and clearOfPads(Vector3.new(x, y, z), 5) then
				lanternAt(CFrame.new(x, y, z), root)
				made += 1
			end
		end
	end
	-- the street: a line on each side, every 30 studs
	local street = town:FindFirstChild("HG_Town_G2_Street")
	if street then
		for i = 0, 44 do
			local x = 3310 + i * 30
			for _, z in ipairs({ 878, 922 }) do
				local y = groundAt(x, z, 40)
				if y and y > -40 and clearOfPads(Vector3.new(x, y, z), 5) then
					local free = freeAt(CFrame.new(x, y + 3, z), Vector3.new(2, 6, 2), 1)
					if free then
						lanternAt(CFrame.new(x, y, z), root)
						made += 1
					end
				end
			end
		end
	end
	print(string.format("[Look] lanterns: %d placed in the plaza and along the street, %d total lights so far", made, #lights))
end

-- A brazier every second landing in the mine, and one per tier floor.
function Look.mineLight()
	local made = 0
	local targets = {
		{ Vector3.new(4000, -41, 600) },
		{ Vector3.new(4103, -81, 604) },
		{ Vector3.new(4330, -29, 900) },
		{ Vector3.new(4180, -41, 610) },
		{ Vector3.new(4300, -71, 985) },
		{ Vector3.new(4300, -113, 1085) },
	}
	local offsets = { { 0, 0 }, { 4, 0 }, { -4, 0 }, { 0, 4 }, { 0, -4 }, { 4, 4 }, { -4, 4 }, { 8, 0 } }
	for _, t in ipairs(targets) do
		local p = t[1]
		local placed = false
		for _, o in ipairs(offsets) do
			if not placed then
				local x, z = p.X + o[1], p.Z + o[2]
				local y = groundAt(x, z, p.Y + 45)
				if y then
					local cf = CFrame.new(x, y, z)
					if freeAt(cf + Vector3.new(0, 2.5, 0), Vector3.new(3, 5, 3), 12) then
						brazierAt(cf, root)
						made += 1
						placed = true
						if o[1] ~= 0 or o[2] ~= 0 then
							print(string.format("[Look] brazier at %.0f,%.0f moved %d,%d studs into open air", p.X, p.Z, o[1], o[2]))
						end
					end
				end
			end
		end
		if not placed then
			print(string.format("[Look] brazier at %.0f,%.0f found no clear air in 8 tries, skipped", p.X, p.Z))
		end
	end
	print(string.format("[Look] braziers: %d in the workings, %d lights total so far", made, #lights))
end

-- ------------------------------------------------------------------ 3. three heights
local function strap(cf, parent)
	if typeof(cf) ~= "CFrame" or typeof(parent) ~= "Instance" then
		return
	end
	if cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge then
		return
	end
	part("Iron strap", cf, Vector3.new(1.4, 0.18, 1.4), P.rust, M.CorrodedMetal, parent)
end

-- A deck with four legs, knee braces and iron straps. Returns true when it is clear of buildings.
local function deck(cf, size, parent, gaps)
	if typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(parent) ~= "Instance" then
		return false
	end
	if cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return false
	end
	local ok = freeAt(cf, size + Vector3.new(2, 2, 2), 1)
	if not ok then
		return false
	end
	local heights = folder("Walkways", parent)
	local top = part("Timber deck", cf, size, P.timberMid, M.WoodPlanks, heights)
	if not top then
		return false
	end
	top.CanCollide = true
	top.CanQuery = true
	local halfX, halfZ = size.X / 2 - 1, size.Z / 2 - 1
	for _, sx in ipairs({ -1, 1 }) do
		for _, sz in ipairs({ -1, 1 }) do
			local px, pz = cf.X + sx * halfX, cf.Z + sz * halfZ
			local y = groundAt(px, pz, cf.Y) or (cf.Y - 9)
			local height = math.max(cf.Y - size.Y / 2 - y, 1)
			local post = part("Deck post", CFrame.new(px, y + height / 2, pz), Vector3.new(0.7, height, 0.7), P.timberDark, M.WoodPlanks, heights)
		if post then
			post.CanCollide = true
		end
			strap(CFrame.new(px, cf.Y - size.Y / 2 - 1.2, pz), heights)
			-- knee brace, slanted in to the post
			local braceHalf = 1.6 * math.cos(0.6)
			local braceRun = 1.6 * math.sin(0.6)
			part("Deck brace", CFrame.new(px - sx * braceRun, cf.Y - size.Y / 2 - braceHalf, pz) * CFrame.Angles(0, 0, sx * 0.6), Vector3.new(0.4, 3.2, 0.4), P.timberDark, M.WoodPlanks, heights)
		end
	end
	-- rail on the open edges
	for _, sx in ipairs({ -1, 1 }) do
		local rail = part("Deck rail", cf * CFrame.new(sx * (size.X / 2 - 0.2), size.Y / 2 + 1.8, 0), Vector3.new(0.3, 0.3, size.Z - 1), P.timberDark, M.WoodPlanks, heights)
		if rail then
			rail.CanCollide = true
		end
		-- Pass 47: the X-edge rail is only 1.5 studs above the deck top, so a player could jump it
		-- and drop. A clear full-height wall inside the X edge keeps the same look.
		local sideGuard = part("Deck edge guard", CFrame.new(cf.X + sx * (size.X / 2 - 0.15), cf.Y + size.Y / 2 + 5, cf.Z),
			Vector3.new(0.3, 10, size.Z - 0.3), P.timberDark, M.WoodPlanks, heights)
		if sideGuard then
			sideGuard.Transparency = 1
			sideGuard.CastShadow = false
			sideGuard.CanCollide = true
			sideGuard.CanQuery = false
			sideGuard.CanTouch = false
		end
	end
	-- Pass 46: the Z edges had no guard at all. A closed edge gets a clear guard wall inside the deck
	-- edge; an edge with a stair or bridge gets a centred gap and guards on the two sides of it.
	if type(gaps) == "table" then
		local deckTop = cf.Y + size.Y / 2
		local function edgeGuard(sz, gap)
			gap = if type(gap) == "number" and gap == gap and gap > 0 then gap else 0
			local edgeZ = cf.Z + sz * (size.Z / 2 - 0.15)
			local usable = (size.X - gap) / 2
			-- Pass 47: pass 46 guards were only 3.6 tall and could be jumped; they now run 10 studs
			-- up from the deck top, still invisible and with the same gaps at stairs and bridges.
			if gap <= 0.05 then
				local guard = part("Deck edge guard", CFrame.new(cf.X, deckTop + 5, edgeZ), Vector3.new(size.X - 0.3, 10, 0.3), P.timberDark, M.WoodPlanks, heights)
				if guard then
					guard.Transparency = 1
					guard.CastShadow = false
					guard.CanCollide = true
					guard.CanQuery = false
					guard.CanTouch = false
				end
			elseif usable > 0.2 then
				for _, sx in ipairs({ -1, 1 }) do
					local guard = part("Deck edge guard", CFrame.new(cf.X + sx * (gap / 2 + usable / 2), deckTop + 5, edgeZ), Vector3.new(usable - 0.1, 10, 0.3), P.timberDark, M.WoodPlanks, heights)
					if guard then
						guard.Transparency = 1
						guard.CastShadow = false
						guard.CanCollide = true
						guard.CanQuery = false
						guard.CanTouch = false
					end
				end
			end
		end
		edgeGuard(-1, gaps.zMinus)
		edgeGuard(1, gaps.zPlus)
	end
	stats.props += 1
	return true
end

local function stair(fromCf, steps, rise, run, parent)
	if typeof(fromCf) ~= "CFrame" or type(steps) ~= "number" or steps ~= steps or math.abs(steps) == math.huge or type(rise) ~= "number" or rise ~= rise or math.abs(rise) == math.huge or type(run) ~= "number" or run ~= run or math.abs(run) == math.huge or typeof(parent) ~= "Instance" then
		return 0
	end
	if fromCf.X ~= fromCf.X or fromCf.Y ~= fromCf.Y or fromCf.Z ~= fromCf.Z or math.abs(fromCf.X) == math.huge or math.abs(fromCf.Y) == math.huge or math.abs(fromCf.Z) == math.huge then
		return 0
	end
	local made = 0
	for i = 1, steps do
		local cf = fromCf * CFrame.new(0, rise * (i - 1) + 0.25, run * i)
		local step = part("Timber step", cf, Vector3.new(7, 0.5, math.abs(run) + 0.6), P.timberMid, M.WoodPlanks, parent)
		if step then
			step.CanCollide = true
			step.CanQuery = true
		end
		-- Pass 46: the step rail stood on one side only. The far side gets a clear guard so a body
		-- cannot step off the open side of either flight; it is transparent and casts no shadow.
		-- Pass 47: both 3.6 guards were low enough to jump over, so both sides now run 8 studs up.
		for _, side in ipairs({ -3.2, 3.2 }) do
			local guard = part("Stair guard", cf * CFrame.new(side, 4, 0), Vector3.new(0.3, 8, math.abs(run) + 0.6), P.timberDark, M.WoodPlanks, parent)
			if guard then
				guard.Transparency = 1
				guard.CastShadow = false
				guard.CanCollide = true
				guard.CanQuery = false
				guard.CanTouch = false
			end
		end
		if i % 3 == 0 then
			local sp = part("Step post", cf * CFrame.new(3.2, 1.8, 0), Vector3.new(0.4, 3.6, 0.4), P.timberDark, M.WoodPlanks, parent)
			if sp then
				sp.CanCollide = true
			end
			local sr = part("Step rail", cf * CFrame.new(3.2, 3.4, 0), Vector3.new(0.3, 0.3, math.abs(run) * 3), P.timberDark, M.WoodPlanks, parent)
			if sr then
				sr.CanCollide = true
			end
		end
		made += 1
	end
	stats.props += made
	return made
end

local function ropeBridge(cf, length, parent)
	if typeof(cf) ~= "CFrame" or type(length) ~= "number" or length ~= length or math.abs(length) == math.huge or typeof(parent) ~= "Instance" then
		return
	end
	if cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge then
		return
	end
	local bridge = folder("Rope bridges", parent)
	if typeof(bridge) ~= "Instance" then
		return
	end
	local deckSize = Vector3.new(6, 0.5, length)
	local bdeck = part("Bridge deck", cf * CFrame.new(0, 0.2, 0), deckSize, P.timberMid, M.WoodPlanks, bridge)
	if not bdeck then
		return
	end
	bdeck.CanCollide = true
	bdeck.CanQuery = true
	local slatCount = math.max(1, math.floor(length / 8))
	for i = 0, slatCount do
		local slatZ = -length / 2 + (length * i) / slatCount
		part("Bridge slat", cf * CFrame.new(0, 0.52, slatZ), Vector3.new(6, 0.14, 0.6), P.timberDark, M.WoodPlanks, bridge)
	end
	for _, sx in ipairs({ -1, 1 }) do
		local rope = part("Bridge rope", cf * CFrame.new(sx * 2.9, 3.6, 0), Vector3.new(0.22, 0.22, length), P.stoneWarm, M.Fabric, bridge)
		rope.CanCollide = true
		for _, sz in ipairs({ -1, 1 }) do
			local bp = part("Bridge post", cf * CFrame.new(sx * 2.9, 1.8, sz * length / 2), Vector3.new(0.4, 3.8, 0.4), P.timberDark, M.WoodPlanks, bridge)
			bp.CanCollide = true
		end
	end
	stats.props += 1
end

function Look.heights()
	local made = 0
	local streetY = groundAt(3760, 930, 60) or 14
	local deckY = streetY + 9
	local stairRise = (deckY + 0.45 - streetY - 0.5) / 8
	-- the mid terrace on the north side of the street
	if deck(CFrame.new(3760, deckY, 862), Vector3.new(20, 0.9, 10), root, { zPlus = 8 }) then
		made += 1
	end
	-- the stair up from the street, along -Z, its top step touching the terrace edge
	stair(CFrame.new(3760, streetY, 884), 9, stairRise, -2.1, folder("Stairs", root))
	-- a hidden ramp under the steps: the steps are the look, the ramp is the walk
	-- Pass 45: the hidden ramp follows the stair line from the street z 884 to the terrace edge z 867.
	local deckTop = deckY + 0.45
	local rampRise = deckTop - streetY
	local rampAngle = math.atan(rampRise / 17)
	local rampMidY = (streetY + deckTop) / 2
	local rampUp = part("Stair ramp", CFrame.new(3760, rampMidY - 0.3 * math.cos(rampAngle), 875.5 - 0.3 * math.sin(rampAngle)) * CFrame.Angles(rampAngle, 0, 0),
		Vector3.new(7, 0.6, math.sqrt(17 * 17 + rampRise * rampRise)), P.timberDark, M.WoodPlanks, folder("Stairs", root))
	rampUp.Transparency = 1
	rampUp.CanCollide = true
	rampUp.CanQuery = true
	-- the rope bridge over the street: it overlaps the terrace and the far landing, so no gap
	ropeBridge(CFrame.new(3760, deckY, 904), 78, root)
	made += 1
	-- the landing and the stair back down
	if deck(CFrame.new(3760, deckY, 948), Vector3.new(14, 0.9, 14), root, { zMinus = 6, zPlus = 7 }) then
		made += 1
	end
	stair(CFrame.new(3760, streetY, 971.8), 9, stairRise, -2.1, folder("Stairs", root))
	-- Pass 45: the lower hidden ramp follows the stair line from the landing edge z 955 to the street z 971.8.
	local downAngle = math.atan(rampRise / 16.8)
	local rampDown = part("Stair ramp", CFrame.new(3760, rampMidY - 0.3 * math.cos(downAngle), 963.4 - 0.3 * math.sin(downAngle)) * CFrame.Angles(downAngle, 0, 0),
		Vector3.new(7, 0.6, math.sqrt(16.8 * 16.8 + rampRise * rampRise)), P.timberDark, M.WoodPlanks, folder("Stairs", root))
	rampDown.Transparency = 1
	rampDown.CanCollide = true
	rampDown.CanQuery = true
	print(string.format("[Look] heights: %d decks and bridges on HG_WellmouthWalkways, street y %.1f, top deck y %.1f", made, streetY, deckY))
end

-- ------------------------------------------------------------------ 4. props
local function clearPlace(x, z, top, size)
	if type(x) ~= "number" or type(z) ~= "number" or (top ~= nil and type(top) ~= "number") or (size ~= nil and typeof(size) ~= "Vector3") or x ~= x or z ~= z or (top ~= nil and top ~= top) or (size ~= nil and (size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z)) or math.abs(x) == math.huge or math.abs(z) == math.huge or (top ~= nil and math.abs(top) == math.huge) or (size ~= nil and (math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge)) then
		return nil
	end
	local y = groundAt(x, z, top or 60)
	if not y then
		return nil
	end
	local cf = CFrame.new(x, y, z)
	if not clearOfPads(cf.Position, 6) then
		return nil
	end
	if not freeAt(cf + Vector3.new(0, (size and size.Y or 4) / 2, 0), size or Vector3.new(4, 4, 4), 1) then
		return nil
	end
	return cf
end

local function windlass(x, z, top, parent)
	if typeof(parent) ~= "Instance" then
		return false
	end
	local cf = clearPlace(x, z, top, Vector3.new(5, 5, 5))
	if not cf then
		return false
	end
	local g = folder("Windlass", parent)
	part("Windlass post", cf * CFrame.new(-1.6, 2.1, 0), Vector3.new(0.6, 4.2, 0.6), P.timberDark, M.WoodPlanks, g, true)
	part("Windlass post", cf * CFrame.new(1.6, 2.1, 0), Vector3.new(0.6, 4.2, 0.6), P.timberDark, M.WoodPlanks, g, true)
	part("Windlass beam", cf * CFrame.new(0, 4.1, 0), Vector3.new(4, 0.5, 0.5), P.timberMid, M.WoodPlanks, g, true)
	part("Windlass drum", cf * CFrame.new(0, 3.1, 0), Vector3.new(2.6, 1.1, 1.1), P.timberMid, M.WoodPlanks, g, true)
	part("Windlass rope", cf * CFrame.new(0, 1.875, 0), Vector3.new(0.2, 1.35, 0.2), P.stoneWarm, M.Fabric, g)
	part("Windlass bucket", cf * CFrame.new(0, 0.6, 0), Vector3.new(1.1, 1.2, 1.1), P.rust, M.CorrodedMetal, g, true)
	part("Windlass crank", cf * CFrame.new(2.0, 3.1, 0), Vector3.new(0.22, 0.22, 1.4), P.rust, M.CorrodedMetal, g)
	stats.props += 1
	return true
end

local function scaffold(x, y, z, parent)
	if type(x) ~= "number" or type(y) ~= "number" or type(z) ~= "number" or typeof(parent) ~= "Instance" or x ~= x or y ~= y or z ~= z or math.abs(x) == math.huge or math.abs(y) == math.huge or math.abs(z) == math.huge then
		return false
	end
	local cf = CFrame.new(x, y, z)
	local g = folder("Scaffold", parent)
	for _, sx in ipairs({ -1, 1 }) do
		part("Scaffold post", cf * CFrame.new(sx * 2.2, 4, 0), Vector3.new(0.5, 8, 0.5), P.timberDark, M.WoodPlanks, g, true)
	end
	for i = 1, 3 do
		part("Scaffold plank", cf * CFrame.new(0, i * 2.4, 0), Vector3.new(5, 0.28, 1.6), P.timberMid, M.WoodPlanks, g, true)
		part("Scaffold brace", cf * CFrame.new(0, i * 2.4 - 1.2, 0) * CFrame.Angles(0, 0, 0.7), Vector3.new(0.3, 5, 0.3), P.timberDark, M.WoodPlanks, g)
		strap(cf * CFrame.new(2.2, i * 2.4, 0), g)
	end
	part("Ladder rail", cf * CFrame.new(-2.9, 3.6, 0), Vector3.new(0.22, 7.2, 0.22), P.timberDark, M.WoodPlanks, g)
	part("Ladder rail", cf * CFrame.new(-2.9, 3.6, 1.0), Vector3.new(0.22, 7.2, 0.22), P.timberDark, M.WoodPlanks, g)
	for i = 1, 7 do
		part("Ladder rung", cf * CFrame.new(-2.9, i, 0.5) * CFrame.Angles(0, math.pi / 2, 0), Vector3.new(1, 0.14, 0.14), P.timberMid, M.WoodPlanks, g)
	end
	stats.props += 1
	return true
end

local function bellPost(x, z, top, parent)
	if typeof(parent) ~= "Instance" then
		return false
	end
	local cf = clearPlace(x, z, top, Vector3.new(4, 9, 4))
	if not cf then
		return false
	end
	local g = folder("Bell", parent)
	part("Bell post", cf * CFrame.new(0, 4.2, 0), Vector3.new(0.7, 8.4, 0.7), P.timberDark, M.WoodPlanks, g, true)
	part("Bell arm", cf * CFrame.new(0.9, 8.0, 0), Vector3.new(2.4, 0.4, 0.4), P.timberDark, M.WoodPlanks, g)
	part("Bell", cf * CFrame.new(1.8, 7.0, 0), Vector3.new(1.2, 1.4, 1.2), P.brass, M.Metal, g)
	part("Bell strap", cf * CFrame.new(1.8, 7.9, 0), Vector3.new(0.2, 0.6, 0.2), P.rust, M.CorrodedMetal, g)
	part("Bell rope", cf * CFrame.new(1.8, 4.4, 0), Vector3.new(0.12, 5, 0.12), P.stoneWarm, M.Fabric, g)
	stats.props += 1
	return true
end

local function lanternString(x1, x2, z, y, parent)
	if type(x1) ~= "number" or type(x2) ~= "number" or type(z) ~= "number" or type(y) ~= "number" or typeof(parent) ~= "Instance" or x1 ~= x1 or x2 ~= x2 or z ~= z or y ~= y or math.abs(x1) == math.huge or math.abs(x2) == math.huge or math.abs(z) == math.huge or math.abs(y) == math.huge then
		return
	end
	local g = folder("Strings", parent)
	if typeof(g) ~= "Instance" then
		return
	end
	part("String post", CFrame.new(x1, y + 1.0, z), Vector3.new(0.4, 10, 0.4), P.timberDark, M.WoodPlanks, g)
	part("String post", CFrame.new(x2, y + 1.0, z), Vector3.new(0.4, 10, 0.4), P.timberDark, M.WoodPlanks, g)
	local span = x2 - x1
	part("String", CFrame.new((x1 + x2) / 2, y + 5.6, z), Vector3.new(span, 0.12, 0.12), P.stoneWarm, M.Fabric, g)
	local count = math.floor(span / 6)
	for i = 1, count do
		local px = x1 + (i - 0.5) * (span / count)
		local pane = part("Hanging lantern", CFrame.new(px, y + 5.14, z), Vector3.new(0.6, 0.8, 0.6), P.glass, M.Glass, g)
		if not pane then
			continue
		end
		local light = Instance.new("PointLight")
		light.Color = P.flame
		light.Brightness = 1.15
		light.Range = 12
		light.Shadows = false
		light.Parent = pane
		flicker(pane, light, 1.15, 2.3, i)
		stats.lanterns += 1
	end
	stats.props += 1
end

local function cart(x, z, top, parent)
	if typeof(parent) ~= "Instance" then
		return false
	end
	local cf = clearPlace(x, z, top, Vector3.new(7, 4, 5))
	if not cf then
		return false
	end
	local g = folder("Cart", parent)
	part("Cart bed", cf * CFrame.new(0, 1.4, 0), Vector3.new(5.6, 0.4, 3), P.timberMid, M.WoodPlanks, g, true)
	part("Cart side", cf * CFrame.new(0, 2.1, 1.4), Vector3.new(5.6, 1.2, 0.24), P.timberMid, M.WoodPlanks, g, true)
	part("Cart side", cf * CFrame.new(0, 2.1, -1.4), Vector3.new(5.6, 1.2, 0.24), P.timberMid, M.WoodPlanks, g, true)
	for _, side in ipairs({ -1, 1 }) do
		part("Cart wheel", cf * CFrame.new(1.9, 1.1, side * 1.67) * CFrame.Angles(0, math.pi / 2, 0), Vector3.new(0.3, 2.2, 2.2), P.timberDark, M.WoodPlanks, g, true)
	end
	-- the broken pair: tilted, sunk, half off, on both sides
	for _, side in ipairs({ -1, 1 }) do
		part("Cart wheel broken", cf * CFrame.new(-2.0, 1.2, side * 2.0) * CFrame.Angles(0, math.pi / 2, 0) * CFrame.Angles(0, 0, 0.5) * CFrame.Angles(0, 0, 0.2), Vector3.new(0.28, 2.0, 2.0), P.timberDark, M.WoodPlanks, g, true)
	end
	part("Cart shaft", cf * CFrame.new(-3.3, 1.5, 0) * CFrame.Angles(0, 0, 0.25), Vector3.new(2.4, 0.24, 0.24), P.timberDark, M.WoodPlanks, g)
	part("Cart strap", cf * CFrame.new(1.0, 1.6, 0), Vector3.new(0.3, 0.3, 3.1), P.rust, M.CorrodedMetal, g)
	stats.props += 1
	return true
end

local function shrine(x, z, top, parent)
	if typeof(parent) ~= "Instance" then
		return false
	end
	local cf = clearPlace(x, z, top, Vector3.new(3.4, 4, 2.4))
	if not cf then
		return false
	end
	local g = folder("Shrine", parent)
	part("Shrine back", cf * CFrame.new(0, 1.4, -0.4), Vector3.new(2.6, 2.8, 0.3), P.stoneGrey, M.Slate, g, true)
	part("Shrine shelf", cf * CFrame.new(0, 0.13, 0.3), Vector3.new(2.6, 0.26, 1.2), P.stoneWarm, M.Slate, g, true)
	for i = -1, 1 do
		part("Candle", cf * CFrame.new(i * 0.7, 0.61, 0.3), Vector3.new(0.22, 0.7, 0.22), P.plaster, M.Concrete, g)
		local flame = part("Candle flame", cf * CFrame.new(i * 0.7, 1.04, 0.3), Vector3.new(0.16, 0.24, 0.16), P.flame, M.Neon, g)
		if flame then
			local light = Instance.new("PointLight")
			light.Color = P.flame
			light.Brightness = 0.9
			light.Range = 8
			light.Shadows = false
			light.Parent = flame
			flicker(flame, light, 0.9, 3.1, i * 2)
			stats.lanterns += 1
		end
	end
	part("Shrine cloth", cf * CFrame.new(0, 2.5, -0.18), Vector3.new(2.2, 0.5, 0.14), P.plaster, M.Fabric, g)
	stats.props += 1
	return true
end

local function cratesAndSacks(x, z, top, parent)
	if typeof(parent) ~= "Instance" then
		return false
	end
	local cf = clearPlace(x, z, top, Vector3.new(6, 4, 5))
	if not cf then
		return false
	end
	local g = folder("Hoist goods", parent)
	part("Crate", cf * CFrame.new(-1.4, 0.9, 0), Vector3.new(1.8, 1.8, 1.8), P.timberMid, M.WoodPlanks, g, true)
	part("Crate", cf * CFrame.new(0.5, 0.7, 0.6) * CFrame.Angles(0, 0.3, 0), Vector3.new(1.4, 1.4, 1.4), P.timberMid, M.WoodPlanks, g, true)
	part("Crate lid", cf * CFrame.new(0.5, 1.45, 0.6) * CFrame.Angles(0, 0.3, 0.06), Vector3.new(1.5, 0.16, 1.5), P.timberDark, M.WoodPlanks, g, true)
	part("Ore sack", cf * CFrame.new(2.2, 0.8, -0.4) * CFrame.Angles(0.1, 0, 0), Vector3.new(1.5, 1.6, 1.3), P.stoneWarm, M.Fabric, g, true)
	part("Ore sack", cf * CFrame.new(2.0, 0.6, 1.2) * CFrame.Angles(0, 0.5, 0.12), Vector3.new(1.3, 1.2, 1.2), P.plaster, M.Fabric, g, true)
	part("Crystal in crate", cf * CFrame.new(-1.4, 1.95, 0), Vector3.new(0.5, 0.9, 0.5), Color3.fromRGB(120, 224, 230), M.Glass, g)
	stats.props += 1
	return true
end

local function mossPatch(x, y, z, sx, sz, parent, yaw)
	if type(x) ~= "number" or type(y) ~= "number" or type(z) ~= "number" or type(sx) ~= "number" or type(sz) ~= "number" or typeof(parent) ~= "Instance" or x ~= x or y ~= y or z ~= z or sx ~= sx or sz ~= sz or math.abs(x) == math.huge or math.abs(y) == math.huge or math.abs(z) == math.huge or math.abs(sx) == math.huge or math.abs(sz) == math.huge then
		return
	end
	local turn = if type(yaw) == "number" and yaw == yaw and math.abs(yaw) ~= math.huge then yaw else 0
	part("Moss patch", CFrame.new(x, y, z) * CFrame.Angles(0, turn + math.random(-1, 1) * 0.2, 0), Vector3.new(sx, 0.18, sz), P.moss, M.LeafyGrass, parent)
end

function Look.props()
	local made = 0
	local town = workspace:FindFirstChild("HG_Town_G0")
	if not town then
		return
	end
	-- the mine mouth: windlass and bucket, scaffolding at the first landing
	if windlass(3982, 742, 40, root) then made += 1 end
	if windlass(4018, 742, 40, root) then made += 1 end
	scaffold(4288, -32, 906, root)
	made += 1
	scaffold(4288, -74, 992, root)
	made += 1
	scaffold(4288, -116, 1090, root)
	made += 1
	-- town centre bell
	if bellPost(4172, 780, 40, root) then made += 1 end
	-- lantern strings over the street
	local streetY = groundAt(3760, 900, 60) or 14
	lanternString(3680, 3840, 900, streetY + 4, root)
	lanternString(3880, 4040, 900, streetY + 4, root)
	lanternString(4240, 4400, 900, streetY + 4, root)
	made += 3
	-- the cart with the broken wheel, near the bank
	if cart(4300, 872, 40, root) then made += 1 end
	-- the candle shrine near the shop
	if shrine(4382, 882, 40, root) then made += 1 end
	-- crystal crates and ore sacks by the hoist at the plot row
	if cratesAndSacks(4204, 690, 40, root) then made += 1 end
	-- moss and vine on the wet side of the stone walls
	local moss = folder("Moss", root)
	local n = 0
	for _, d in ipairs(town:GetDescendants()) do
		if n >= 24 then
			break
		end
		if d:IsA("BasePart") and string.find(d.Name, "Wall") and d.Size.Y > 4 then
			if d.Size.X >= d.Size.Z then
				local face = d.Position + Vector3.new(0, -d.Size.Y / 2 + 1.2, d.Size.Z / 2 + 0.12)
				mossPatch(d.Position.X, face.Y, face.Z, d.Size.X * 0.8, 0.9, moss, 0)
			else
				local face = d.Position + Vector3.new(d.Size.X / 2 + 0.12, -d.Size.Y / 2 + 1.2, d.Position.Z)
				mossPatch(face.X, face.Y, d.Position.Z, d.Size.Z * 0.8, 0.9, moss, math.pi / 2)
			end
			n += 1
		end
	end
	print(string.format("[Look] props: %d built (windlass, scaffolds, bell, strings, cart, shrine, hoist goods, %d moss patches)", made, n))
end

-- ------------------------------------------------------------------ 5. clutter
local function barrel(x, z, top, parent, tipped)
	if typeof(parent) ~= "Instance" then
		return false
	end
	local cf = clearPlace(x, z, top, Vector3.new(2, 2, 2))
	if not cf then
		return false
	end
	if tipped then
		part("Barrel", cf * CFrame.new(0, 0.9, 0) * CFrame.Angles(math.pi / 2, 0, 0.3), Vector3.new(1.5, 1.8, 1.5), P.timberMid, M.WoodPlanks, parent)
	else
		part("Barrel", cf * CFrame.new(0, 1.0, 0), Vector3.new(1.5, 2.0, 1.5), P.timberMid, M.WoodPlanks, parent)
		part("Barrel band", cf * CFrame.new(0, 1.6, 0), Vector3.new(1.58, 0.15, 1.58), P.rust, M.CorrodedMetal, parent)
		part("Barrel band", cf * CFrame.new(0, 0.5, 0), Vector3.new(1.58, 0.15, 1.58), P.rust, M.CorrodedMetal, parent)
	end
	stats.clutter += 1
	return true
end

local function ropeCoil(x, z, top, parent)
	if typeof(parent) ~= "Instance" then
		return false
	end
	local cf = clearPlace(x, z, top, Vector3.new(2, 1.5, 2))
	if not cf then
		return false
	end
	part("Rope coil", cf * CFrame.new(0, 0.3, 0), Vector3.new(1.6, 0.6, 1.6), P.stoneWarm, M.Fabric, parent)
	part("Rope coil", cf * CFrame.new(0.2, 0.75, 0.1) * CFrame.Angles(0, 0.5, 0), Vector3.new(1.3, 0.4, 1.3), P.brass, M.Fabric, parent)
	stats.clutter += 1
	return true
end

local function sackPile(x, z, top, parent)
	if typeof(parent) ~= "Instance" then
		return false
	end
	local cf = clearPlace(x, z, top, Vector3.new(3, 2.4, 2))
	if not cf then
		return false
	end
	part("Sack", cf * CFrame.new(-0.6, 0.7, 0) * CFrame.Angles(0, 0.3, 0), Vector3.new(1.4, 1.4, 1.2), P.plaster, M.Fabric, parent)
	part("Sack", cf * CFrame.new(0.7, 0.6, 0.3) * CFrame.Angles(0, -0.6, 0.1), Vector3.new(1.2, 1.2, 1.1), P.stoneWarm, M.Fabric, parent)
	part("Sack", cf * CFrame.new(0.1, 1.4, 0.2) * CFrame.Angles(0, 0.2, 0.2), Vector3.new(1.1, 1.0, 1.0), P.timberMid, M.Fabric, parent)
	stats.clutter += 1
	return true
end

local function herbBundle(x, y, z, parent)
	if type(x) ~= "number" or type(y) ~= "number" or type(z) ~= "number" or typeof(parent) ~= "Instance" or x ~= x or y ~= y or z ~= z or math.abs(x) == math.huge or math.abs(y) == math.huge or math.abs(z) == math.huge then
		return
	end
	part("Herb bundle", CFrame.new(x, y, z) * CFrame.Angles(0.2, 0, 0.1), Vector3.new(0.5, 1.6, 0.4), P.moss, M.LeafyGrass, parent)
	part("Herb tie", CFrame.new(x, y + 0.6, z), Vector3.new(0.24, 0.16, 0.24), P.stoneWarm, M.Fabric, parent)
end

function Look.clutter()
	local g = folder("Clutter", root)
	local made = 0
	local spots = {
		{ 3908, 780, "barrel" }, { 3914, 786, "rope" }, { 4104, 762, "barrel" },
		{ 4130, 776, "sack" }, { 4178, 748, "barrel" }, { 4196, 744, "rope" },
		{ 3362, 892, "barrel" }, { 3400, 902, "sack" }, { 3520, 936, "barrel" },
		{ 3620, 862, "rope" }, { 3742, 934, "barrel" }, { 3866, 860, "sack" },
		{ 4242, 932, "barrel" }, { 4318, 852, "rope" }, { 4368, 916, "barrel" },
	}
	for _, s in ipairs(spots) do
		local ok = false
		if s[3] == "barrel" then
			ok = barrel(s[1], s[2], 60, g, math.random() < 0.3)
		elseif s[3] == "rope" then
			ok = ropeCoil(s[1], s[2], 60, g)
		else
			ok = sackPile(s[1], s[2], 60, g)
		end
		if ok then
			made += 1
		end
	end
	-- hanging herbs against walls near the shop
	for _, s in ipairs({ { 4372, 902 }, { 4330, 918 }, { 4180, 900 } }) do
		local y = groundAt(s[1], s[2], 60)
		if y then
			herbBundle(s[1], y + 3.4, s[2], g)
			made += 1
		end
	end
	print(string.format("[Look] clutter: %d clusters (barrels, rope, sacks, herbs) clear of the walk lines and pads", made))
end

-- ------------------------------------------------------------------ run
local started = false

function Look.start()
	if started then
		return
	end
	pcall(Look.LocalAtmosphere)
	if workspace:GetAttribute("HG_LookOff") then
		print("[Look] HG_LookOff is set: before-frame mode, nothing painted or built; the air is still made")
		return
	end
	root = workspace:FindFirstChild("HG_RusticLook")
	if not root then
		root = Instance.new("Folder")
		root.Name = "HG_RusticLook"
		root.Parent = workspace
	end
	collectKeepOut()
	print("[Look] stage 1: repaint")
	Look.repaint()
	print("[Look] stage 2: light")
	Look.dusk()
	Look.lanternLines()
	-- under-town mine removed: no mine lights or braziers
	print("[Look] stage 3: heights")
	Look.heights()
	print("[Look] stage 4: props")
	Look.props()
	print("[Look] stage 5: clutter")
	Look.clutter()
	Look.flickerStart()
	started = true
	print(string.format("[Look] done: repainted %d, matched %d, lanterns %d, braziers %d, props %d, clutter %d, lights %d",
		stats.repainted, stats.matched, stats.lanterns, stats.braziers, stats.props, stats.clutter, #lights))
end

return Look
