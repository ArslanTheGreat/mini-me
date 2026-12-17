--!nonstrict
-- ServerScriptService/BetaServer/VaultFix
-- Pass 73: recolour the parts found by ray, not by guess. Then narrow the room and thin the shaft.

local M = Enum.Material
local Vault = {}

local TIER = { "VillageCavern", "Tier_vault" }

local function tier()
	local cur = workspace
	for _, n in ipairs(TIER) do
		cur = cur and cur:FindFirstChild(n)
	end
	return cur
end

local function brightest(label)
	local t = tier()
	if not t then
		print("[Fix] no Tier_vault")
		return
	end
	local list = {}
	for _, d in ipairs(t:GetDescendants()) do
		if d:IsA("BasePart") then
			local v = math.max(d.Color.R, d.Color.G, d.Color.B) * 255
			table.insert(list, { v = v, s = string.format("%.0f | %s | %d,%d,%d | %s", v, d:GetFullName(),
				math.floor(d.Color.R * 255), math.floor(d.Color.G * 255), math.floor(d.Color.B * 255), tostring(d.Material)) })
		end
	end
	table.sort(list, function(a, b)
		return a.v > b.v
	end)
	local rows = { string.format("[Fix] %s: ten brightest in Tier_vault", label) }
	for i = 1, math.min(10, #list) do
		table.insert(rows, "[Fix]   " .. list[i].s)
	end
	print(table.concat(rows, "\n"))
end

local started = false

function Vault.start()
	if started then
		return
	end
	local t = tier()
	if not t then
		return
	end
	-- Pass 18 round 3: read the real vault chamber attributes instead of the old 4348, 1143 guess.
	local function attrNumber(name: string, fallback: number): number
		local value = t:GetAttribute(name)
		if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
			return fallback
		end
		return value
	end
	local cx = attrNumber("ChamberX", 4360)
	local cz = attrNumber("ChamberZ", 1140)
	local floorY = attrNumber("FloorY", -118)
	local DOORWAY_Z = 1135
	started = true
	brightest("before")

	local counts = { ceiling = 0, wall = 0, floor = 0, lantern = 0, other = 0 }
	for _, d in ipairs(t:GetDescendants()) do
		if d:IsA("BasePart") then
			local n = string.lower(d.Name)
			local v = math.max(d.Color.R, d.Color.G, d.Color.B) * 255
			if string.find(n, "ceiling") then
				d.Color = Color3.fromRGB(60, 60, 64)
				d.Material = M.Slate
				d.Reflectance = 0.02
				counts.ceiling += 1
			elseif string.find(n, "wall") then
				d.Color = Color3.fromRGB(70, 54, 40)
				d.Material = M.Wood
				d.Reflectance = 0.02
				counts.wall += 1
			elseif string.find(n, "floor") then
				d.Color = Color3.fromRGB(62, 58, 54)
				d.Material = M.Slate
				d.Reflectance = 0.03
				counts.floor += 1
			elseif string.find(n, "lantern") then
				d.Color = Color3.fromRGB(210, 170, 120)
				d.Transparency = math.max(d.Transparency, 0.5)
				local l = d:FindFirstChildOfClass("PointLight")
				if l then
					l.Brightness = 0.9
					l.Range = 14
				end
				counts.lantern += 1
			elseif v > 90 and not string.find(n, "seam") and not string.find(n, "shard") then
				d.Color = Color3.fromRGB(78, 74, 70)
				d.Material = M.Slate
				d.Reflectance = 0.03
				counts.other += 1
			end
		end
	end
	print(string.format("[Fix] recoloured ceiling %d, wall %d, floor %d, lantern %d, other %d",
		counts.ceiling, counts.wall, counts.floor, counts.lantern, counts.other))
	brightest("after")

	-- narrow the room: pack walls bring it to about 30 wide and 50 long
	local old = workspace:FindFirstChild("HG_Narrow")
	if old then
		old:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = "HG_Narrow"
	folder.Parent = workspace
	local made = 0
	local function block(name, cf, size, col, mat)
		local p = Instance.new("Part")
		p.Name = name
		p.Anchored = true
		p.CanCollide = true
		p.CanQuery = false
		p.CanTouch = false
		p.CFrame = cf
		p.Size = size
		p.Color = col
		p.Material = mat
		p.Parent = folder
		made += 1
		return p
	end
	for side = -1, 1, 2 do
		for i = 0, 9 do
			local z = cz - 25 + i * 5
			if side == 1 and math.abs(z - DOORWAY_Z) <= 2.6 then
				continue
			end
			block("Pack wall", CFrame.new(cx + side * 15, floorY + 5, z) * CFrame.Angles(0, math.rad((i % 5) * 3), 0),
				Vector3.new(1.6, 10, 4.6), (i % 2 == 0) and Color3.fromRGB(62, 58, 54) or Color3.fromRGB(74, 70, 66), M.Slate)
		end
	end
	for _, z in ipairs({ cz - 24, cz - 8, cz + 8, cz + 24 }) do
		block("Narrow prop", CFrame.new(cx - 12, floorY + 4, z), Vector3.new(0.8, 8, 0.8), Color3.fromRGB(74, 56, 40), M.Wood)
		if math.abs(z - DOORWAY_Z) <= 5 then
			continue
		end
		block("Narrow prop", CFrame.new(cx + 12, floorY + 4, z), Vector3.new(0.8, 8, 0.8), Color3.fromRGB(74, 56, 40), M.Wood)
		block("Narrow beam", CFrame.new(cx, floorY + 8, z), Vector3.new(24, 0.7, 0.7), Color3.fromRGB(66, 50, 36), M.Wood)
	end
	print(string.format("[Fix] narrowed the room: %d parts, about 30 wide and 50 long", made))

	-- the shaft of light: 4.5 studs wide, falling on the seams
	local dress = workspace:FindFirstChild("HG_VaultDress")
	local shaft = dress and dress:FindFirstChild("Shaft of light")
	if shaft then
		shaft.Size = Vector3.new(4.5, 26, 4.5)
		shaft.CFrame = CFrame.new(cx, floorY + 13, cz)
		local sl = shaft:FindFirstChildOfClass("SpotLight")
		if sl then
			sl.Angle = 26
			sl.Brightness = 1.4
			sl.Range = 36
		end
		print("[Fix] shaft of light: 4.5 studs wide, spot 26 degrees, 1.4, range 36")
	end
end

return Vault
