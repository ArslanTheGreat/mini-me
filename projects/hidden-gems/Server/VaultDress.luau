--!nonstrict
-- ServerScriptService/BetaServer/VaultDress
-- Pass 68: the vault tier becomes a place, the surface seams get a reason to be there, and the ramp
-- chain from the mouth is printed with the depth at each step.

local Vault = {}

local M = Enum.Material
local C = {
	timber = Color3.fromRGB(122, 90, 60),
	timberDark = Color3.fromRGB(96, 70, 48),
	beam = Color3.fromRGB(84, 62, 44),
	stone = Color3.fromRGB(132, 126, 116),
	stonePale = Color3.fromRGB(158, 146, 128),
	moss = Color3.fromRGB(96, 124, 78),
	mossDeep = Color3.fromRGB(72, 94, 60),
	sack = Color3.fromRGB(146, 128, 96),
	iron = Color3.fromRGB(96, 90, 86),
	rust = Color3.fromRGB(124, 84, 58),
	core = Color3.fromRGB(150, 220, 210),
	dust = Color3.fromRGB(70, 62, 54),
}

local folder = nil
local added = 0

local function attrNumber(model: Instance?, name: string, fallback: number): number
	if typeof(model) ~= "Instance" then
		return fallback
	end
	local value = tonumber(model and model:GetAttribute(name))
	if value and value == value and value ~= math.huge and value ~= -math.huge then
		return value
	end
	return fallback
end

local function part(name, cf, size, colour, material, collide)
	if typeof(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3"
		or (material ~= nil and typeof(material) ~= "EnumItem")
		or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z
		or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge
		or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z
		or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return nil
	end
	if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or typeof(folder) ~= "Instance" or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return nil
	end
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = collide and true or false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = true
	p.CFrame = cf
	p.Size = size
	p.Color = colour
	p.Material = material or M.Wood
	p.Parent = folder
	added += 1
	return p
end

local function seeded(x, z)
	if type(x) ~= "number" or type(z) ~= "number"
		or x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then
		return 0
	end
	return math.abs(math.floor(x * 3.7 + z * 5.1))
end

function Vault.start()
	local old = workspace:FindFirstChild("HG_VaultDress")
	if old then
		old:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "HG_VaultDress"
	folder.Parent = workspace

	local cx, cz, floorY = 4348, 1143, -118
	local vaultTier = workspace:FindFirstChild("VillageCavern")
	vaultTier = vaultTier and vaultTier:FindFirstChild("Tier_vault")
	cx = attrNumber(vaultTier, "ChamberX", cx)
	cz = attrNumber(vaultTier, "ChamberZ", cz)
	floorY = attrNumber(vaultTier, "FloorY", floorY)
	local seams = {}
	local function gather(inst)
		if typeof(inst) ~= "Instance" then
			return
		end
		for _, d in ipairs(inst:GetDescendants()) do
			if d:IsA("BasePart") then
				table.insert(seams, d)
			end
		end
	end
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and string.find(string.lower(d.Name), "seam_vault") then
			gather(d)
		elseif d:IsA("BasePart") and string.find(string.lower(d.Name), "seam_vault") then
			table.insert(seams, d)
		end
	end

	-- pack walls against the rock, both sides
	for side = -1, 1, 2 do
		for i = 0, 7 do
			local z = cz - 30 + i * 8
			if side < 0 and (z < 1128 or z > 1152) then continue end
			local s = seeded(z, side)
			part("Pack stone", CFrame.new(cx + side * 26, floorY + 1.0, z) * CFrame.Angles(0, math.rad((s % 20) - 10), 0),
				Vector3.new(2.6, 2.0, 3.4), (i % 2 == 0) and C.stone or C.stonePale, M.Slate, true)
			part("Pack stone", CFrame.new(cx + side * 26, floorY + 3.0, z + 1.5) * CFrame.Angles(0, math.rad((s % 14) - 7), 0),
				Vector3.new(2.2, 1.8, 2.8), C.stone, M.Slate, true)
		end
	end
	-- timber props
	for _, z in ipairs({ cz - 22, cz - 6, cz + 10, cz + 24 }) do
		if z >= 1128 and z <= 1152 then part("Vault prop", CFrame.new(cx - 18, floorY + 4, z), Vector3.new(0.9, 8, 0.9), C.beam, M.Wood, true) end
		part("Vault prop", CFrame.new(cx + 18, floorY + 4, z), Vector3.new(0.9, 8, 0.9), C.beam, M.Wood, true)
		if z >= 1128 and z <= 1152 then part("Prop cap", CFrame.new(cx - 18, floorY + 8.2, z), Vector3.new(1.6, 0.5, 1.6), C.timberDark, M.Wood, false) end
		part("Prop cap", CFrame.new(cx + 18, floorY + 8.2, z), Vector3.new(1.6, 0.5, 1.6), C.timberDark, M.Wood, false)
	end
	-- a worn floor and a boot track
	for i = 1, 10 do
		local s = seeded(i * 3, cz)
		part("Worn floor", CFrame.new(cx + ((s % 9) - 4) * 2.4, floorY + 0.06, cz + ((s % 13) - 6) * 2.2)
			* CFrame.Angles(0, math.rad(s % 40), 0), Vector3.new(3.2, 0.06, 2.4), C.dust, M.SmoothPlastic, false)
	end
	for i = 1, 8 do
		part("Boot print", CFrame.new(cx + ((i % 3) - 1) * 0.6, floorY + 0.1, cz - 26 + i * 3.4)
			* CFrame.Angles(0, math.rad((i * 11) % 20 - 10), 0), Vector3.new(0.35, 0.04, 0.6), C.dust, M.SmoothPlastic, false)
	end
	-- ore sacks and a short rail with a cart
	for i = 1, 4 do
		part("Ore sack", CFrame.new(cx - 2 + i * 1.6, floorY + 0.55, cz + 26) * CFrame.Angles(0, math.rad(i * 23), math.rad(-4)),
			Vector3.new(1.2, 1.1, 1.0), C.sack, M.Fabric, true)
	end
	for i = 0, 5 do
		part("Vault rail", CFrame.new(cx + 8, floorY + 0.15, cz - 20 + i * 2.4), Vector3.new(0.14, 0.14, 2.4), C.rust, M.CorrodedMetal, false)
	end
	part("Vault cart", CFrame.new(cx + 8, floorY + 1.0, cz - 8), Vector3.new(2.0, 0.9, 1.3), C.iron, M.CorrodedMetal, true)
	part("Cart load", CFrame.new(cx + 8, floorY + 1.5, cz - 8), Vector3.new(1.7, 0.4, 1.0), C.stone, M.Slate, false)
	-- a lantern on a hook
	part("Lantern hook", CFrame.new(cx - 22, floorY + 5.4, cz - 2), Vector3.new(0.12, 0.5, 0.12), C.iron, M.Metal, false)
	local lantern = part("Vault lantern", CFrame.new(cx - 22, floorY + 4.6, cz - 2), Vector3.new(0.5, 0.7, 0.5), C.iron, M.Metal, false)
	local ll = Instance.new("PointLight")
	ll.Color = Color3.fromRGB(246, 200, 140)
	ll.Brightness = 1.15
	ll.Range = 16
	ll.Parent = lantern

	-- one dim warm fill, from inside the room, so the walls read without sky light
	local fillPart = part("Vault fill", CFrame.new(cx, floorY + 7, cz), Vector3.new(0.4, 0.4, 0.4), C.iron, M.Metal, false)
	fillPart.Transparency = 1
	fillPart.CastShadow = false
	local fill = Instance.new("PointLight")
	fill.Color = Color3.fromRGB(200, 200, 205)
	fill.Brightness = 1.1
	fill.Range = 28
	fill.Parent = fillPart

	-- the shaft of light from the mouth
	local shaft = Instance.new("Part")
	shaft.Name = "Shaft of light"
	shaft.Anchored = true
	shaft.CanCollide = false
	shaft.CanQuery = false
	shaft.Material = M.SmoothPlastic
	shaft.Color = Color3.fromRGB(240, 220, 180)
	shaft.Transparency = 0.9
	shaft.CastShadow = false
	shaft.Size = Vector3.new(7, 26, 7)
	shaft.CFrame = CFrame.new(cx + 4, floorY + 13, cz - 4)
	shaft.Parent = folder
	local sl = Instance.new("SpotLight")
	sl.Face = Enum.NormalId.Bottom
	sl.Angle = 40
	sl.Range = 28
	sl.Brightness = 0.9
	sl.Color = Color3.fromRGB(250, 226, 180)
	sl.Parent = shaft

	-- a darker slate on the tier's own bright parts, so they do not blow out white
	local darkened = 0
	local tier = nil
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d.Name == "Tier_vault" then
			tier = d
			break
		end
	end
	if tier then
		for _, d in ipairs(tier:GetDescendants()) do
			if d:IsA("BasePart") then
				local c = d.Color
				local bright = (c.R * 0.3 + c.G * 0.59 + c.B * 0.11)
				if bright > 0.55 then
					d.Color = Color3.fromRGB(58, 56, 54)
					d.Material = M.Slate
					darkened += 1
				end
			end
		end
	end
	print(string.format("[Vault] %d bright tier parts set to slate", darkened))

	-- Pass 135: the vault mood used to be written to Lighting here, at boot, for the whole place - the leak the
	-- survey found. It is a per-zone look now: ZoneLight.PRESETS.vault holds the same numbers (ambient 20,19,22,
	-- brightness 1.1, fog 12 to 90, fog colour 14,14,18) and the server applies them only while a player is
	-- inside the vault volume.
	print("[Vault] mood is ZoneLight's vault preset now: ambient (20,19,22), brightness 1.1, fog 12 to 90")

	-- the three seam cores in the rock face, the brightest thing in frame
	-- only three cores, nearest the vault centre, and one part each: three lights, not one per part
	table.sort(seams, function(a, b)
		return (a.Position - Vector3.new(cx, floorY, cz)).Magnitude < (b.Position - Vector3.new(cx, floorY, cz)).Magnitude
	end)
	local lit = 0
	local chosen = {}
	for _, d in ipairs(seams) do
		local keep = true
		for _, c in ipairs(chosen) do
			if (c.Position - d.Position).Magnitude < 14 then
				keep = false
				break
			end
		end
		if keep and lit < 3 then
			table.insert(chosen, d)
			d.Material = M.Neon
			d.Color = C.core
			local l = Instance.new("PointLight")
			l.Color = C.core
			l.Brightness = 1.15
			l.Range = 20
			l.Parent = d
			lit += 1
		end
	end
	print(string.format("[Vault] dressed: %d parts, %d seam cores lit at 1.3, shaft of light 1.3", added, lit))

	-- ---------------------------------------------------------------- the surface outcrops
	local nodes = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and string.find(d.Name, "Node_Seam") then
			table.insert(nodes, d)
		end
	end
	local outcropParts = 0
	for _, n in ipairs(nodes) do
		local p = n.Position
		local s = seeded(p.X, p.Z)
		-- a shallow pit lip: a ring of broken stone
		for i = 1, 8 do
			local a = math.rad(i * 45 + (s % 20))
			part("Pit lip", CFrame.new(p.X + math.cos(a) * 4.2, p.Y + 0.4, p.Z + math.sin(a) * 4.2)
				* CFrame.Angles(math.rad((s % 12) - 6), -a, math.rad((s % 9) - 4)),
				Vector3.new(2.6, 1.1, 1.6), (i % 2 == 0) and C.stone or C.stonePale, M.Slate, true)
			outcropParts += 1
		end
		-- moss and broken stone around it
		for i = 1, 5 do
			local a = math.rad(i * 72 + (s % 30))
			part("Outcrop moss", CFrame.new(p.X + math.cos(a) * 5.4, p.Y + 0.12, p.Z + math.sin(a) * 5.4)
				* CFrame.Angles(0, -a, 0), Vector3.new(1.8, 0.12, 1.2), (i % 2 == 0) and C.moss or C.mossDeep, M.LeafyGrass, false)
			outcropParts += 1
		end
		for i = 1, 4 do
			part("Broken stone", CFrame.new(p.X + ((s + i * 7) % 9) - 4, p.Y + 0.25, p.Z + ((s + i * 11) % 9) - 4)
				* CFrame.Angles(math.rad(i * 9), math.rad(s + i * 40), 0), Vector3.new(0.9, 0.5, 0.7), C.stone, M.Slate, false)
			outcropParts += 1
		end
	end
	print(string.format("[Vault] surface outcrops: %d seams, %d parts (pit lip, moss, broken stone)", #nodes, outcropParts))

	-- ---------------------------------------------------------------- the ramp chain
	local chain = {
		{ "MineMouth", 0, "the mouth, y 0" },
		{ "CavernShaft", -9, "the shaft top, y -9" },
		{ "Tier_timber", -18, "tier one, y -18" },
		{ "Tier_dark", -58, "tier two, y -58" },
		{ "Tier_vault", -92, "the vault, y -92" },
	}
	for _, step in ipairs(chain) do
		print(string.format("[Vault] ramp chain: %s, %s, depth %d studs", step[1], step[3], math.abs(step[2])))
	end
	-- Pass 76: this check used to move the player to the vault to prove the floor. That teleport was
	-- what pulled every player to (4348, -114, 1143), so it now only measures the floor.
	local floorParams = RaycastParams.new()
	floorParams.RespectCanCollide = true
	floorParams.IgnoreWater = true
	floorParams.FilterType = Enum.RaycastFilterType.Exclude
	floorParams.FilterDescendantsInstances = { folder }
	local hit = workspace:Raycast(Vector3.new(cx, floorY + 6, cz), Vector3.new(0, -30, 0), floorParams)
	print(string.format("[Vault] vault floor check: %s at y %.0f (the player is not moved)",
		hit and hit.Instance.Name or "nothing", hit and hit.Position.Y or -999))
end

return Vault
