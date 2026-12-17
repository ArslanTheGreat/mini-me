--!nonstrict
-- ServerScriptService/BetaServer/VaultSurfaces
-- Pass 71: the vault reads as a deep chamber because of its surfaces, not its lights.
-- Print the colour and material census, apply the palette, print it again.

local Vault = {}

local M = Enum.Material
local IN = { x0 = 4310, x1 = 4390, y0 = -125, y1 = -88, z0 = 1095, z1 = 1195 }

local function inVault(p)
	return p.X >= IN.x0 and p.X <= IN.x1 and p.Y >= IN.y0 and p.Y <= IN.y1 and p.Z >= IN.z0 and p.Z <= IN.z1
end

local function census(label)
	local groups, total = {}, 0
	local brightest, brightName, pinkParts, pinkName = 0, "", 0, ""
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and inVault(d.Position) then
			total += 1
			local c = d.Color
			local key = string.format("%d,%d,%d | %s", math.floor(c.R * 255 + 0.5), math.floor(c.G * 255 + 0.5), math.floor(c.B * 255 + 0.5), tostring(d.Material))
			groups[key] = (groups[key] or 0) + 1
			local v = math.max(c.R, c.G, c.B) * 255
			if v > brightest and not string.find(string.lower(d.Name), "core") then
				brightest, brightName = v, d.Name
			end
			if c.R > 0.78 and c.B > 0.78 and c.G < 0.72 then
				pinkParts += 1
				pinkName = d.Name
			end
		end
	end
	local keys = {}
	for k in pairs(groups) do
		table.insert(keys, k)
	end
	table.sort(keys, function(a, b)
		return groups[a] > groups[b]
	end)
	local rows = { string.format("[Surface] %s: %d parts in %d colour+material groups", label, total, #keys) }
	for _, k in ipairs(keys) do
		table.insert(rows, string.format("[Surface]   %s | %d parts", k, groups[k]))
	end
	print(table.concat(rows, "\n"))
	print(string.format("[Surface] %s: brightest non-core part is %s at value %.0f; pink-ish parts %d (e.g. %s)",
		label, brightName, brightest, pinkParts, pinkName))
end

local started = false

function Vault.start()
	if started then
		return
	end
	started = true
	census("before")

	local changed, dimmed = 0, 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and inVault(d.Position) then
			local n = string.lower(d.Name)
			local mat = d.Material
			local c = d.Color
			local v = math.max(c.R, c.G, c.B) * 255
			local wood = mat == M.Wood or mat == M.WoodPlanks
			if string.find(n, "ceiling") then
				d.Color = Color3.fromRGB(58, 58, 62)
				d.Material = M.Slate
				d.Reflectance = 0.02
				changed += 1
			elseif string.find(n, "wall") then
				d.Color = Color3.fromRGB(70, 54, 40)
				d.Material = M.Wood
				d.Reflectance = 0.02
				changed += 1
			elseif string.find(n, "step") or string.find(n, "floor") or string.find(n, "plinth") then
				d.Color = Color3.fromRGB(72, 68, 64)
				d.Material = M.Slate
				d.Reflectance = 0.04
				changed += 1
			elseif string.find(n, "pack stone") then
				d.Color = Color3.fromRGB(80, 76, 70)
				d.Material = M.Slate
				d.Reflectance = 0.03
				changed += 1
			elseif string.find(n, "ore sack") then
				d.Color = Color3.fromRGB(122, 110, 92)
				d.Material = M.Fabric
				changed += 1
			elseif string.find(n, "prop") or string.find(n, "timber") then
				d.Color = Color3.fromRGB(74, 56, 40)
				d.Material = M.Wood
				d.Reflectance = 0.02
				changed += 1
			elseif string.find(n, "lantern") and not string.find(n, "vault lantern") then
				-- the room has many lamp glasses; dull them so only one stays bright
				d.Color = Color3.fromRGB(196, 156, 110)
				d.Transparency = math.max(d.Transparency, 0.3)
				d.CastShadow = false
				local l = d:FindFirstChildOfClass("PointLight")
				if l then
					l.Brightness = 0.7
					l.Range = 12
				end
				dimmed += 1
			elseif string.find(n, "core") then
				-- the seams stay bright on purpose
			elseif string.find(n, "shard") then
				-- the bulk of the room: dark timber now, not the old pale planks
				d.Color = Color3.fromRGB(74, 56, 40)
				d.Material = M.Wood
				d.Reflectance = 0.02
				changed += 1
			elseif v > 200 then
				-- anything pale is floor or stone: worn dark stone
				d.Color = Color3.fromRGB(66, 62, 58)
				d.Material = M.Slate
				d.Reflectance = 0.03
				changed += 1
			elseif wood then
				d.Color = Color3.fromRGB(74, 56, 40)
				d.Material = M.Wood
				d.Reflectance = 0.02
				changed += 1
			elseif v > 90 then
				d.Color = Color3.fromRGB(78, 76, 74)
				d.Material = M.Slate
				d.Reflectance = 0.03
				changed += 1
			end
		end
	end
	print(string.format("[Surface] recoloured %d parts, dimmed %d extra lantern glasses; seams, the vault lantern and the shaft stay bright",
		changed, dimmed))
	census("after")
end

return Vault
