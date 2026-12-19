--!nonstrict
-- ServerScriptService/BetaServer/HoleGrid
-- Pass 82: cast straight down on a 4 stud grid over every tier and fill the holes with slate.

local HoleGrid = {}

local slate = Color3.fromRGB(74, 70, 66)

-- Pass 139: the "shard" (y -62) and "vault" (y -113) rows sat inside the mine's own tunnels, 13 and 5
-- studs above their real floors, so every 12 x 12 slab the grid made became a false floor across the dark
-- tier and the vault. The two tiers have their own floors, so the grid keeps only the surface route.
local REGIONS = {
	{ name = "route", x0 = 4020, x1 = 4400, z0 = 780, z1 = 900, y = -18 },
}

local function floorParams(): RaycastParams
	local params = RaycastParams.new()
	params.RespectCanCollide = true
	params.IgnoreWater = true
	params.FilterType = Enum.RaycastFilterType.Exclude
	return params
end

local GRID_RAY = floorParams()

-- Nothing is ever filled inside the mine: x 4300..4420, z 884..1200 is the tiers, the pockets and the
-- stairs, and a slab there is a ceiling where a tunnel is.
local function insideMine(at: Vector3): boolean
	if typeof(at) ~= "Vector3" then
		return false
	end
	return at.X >= 4300 and at.X <= 4420 and at.Z >= 884 and at.Z <= 1200
end

local function slabAt(at: Vector3, parent, folderName: string)
	if typeof(at) ~= "Vector3" or typeof(parent) ~= "Instance" then
		return false
	end
	local regionName = if type(folderName) == "string" then folderName else ""
	GRID_RAY.FilterDescendantsInstances = { parent }
	local hit = workspace:Raycast(at + Vector3.new(0, 4, 0), Vector3.new(0, -16, 0), GRID_RAY)
	if hit and hit.Distance < 10 then
		return false
	end
	local y = hit and (hit.Position.Y - 0.5) or (at.Y - 0.5)
	local p = Instance.new("Part")
	p.Name = regionName == "timber" and "Timber floor" or "Tier floor"
	p.Anchored = true
	p.CanCollide = true
	p.CanQuery = true
	p.CanTouch = false
	-- Pass 46: a 12 x 12 slab on a 4 stud grid covered two cells beyond the hole and stuck out over
	-- any open edge. One slab per hole cell.
	p.Size = Vector3.new(4, 1, 4)
	p.CFrame = CFrame.new(at.X, y, at.Z)
	p.Color = slate
	p.Material = Enum.Material.Slate
	p.Parent = parent
	return true
end

local started = false

function HoleGrid.start(walkOnly: boolean?)
	local mapInfo = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Beta_PlaceInfo")
	local mapKey = mapInfo and mapInfo:FindFirstChild("MapKey")
	if mapKey and mapKey:IsA("StringValue") and mapKey.Value ~= "BETA" then
		print("[Grid] map place " .. tostring(mapKey.Value) .. ": BETA hole grid skipped")
		return 0, 0
	end
	if started then
		return
	end
	if walkOnly ~= true then
		walkOnly = nil
	end
	local old = workspace:FindFirstChild("HG_HoleGrid")
	if old then
		old:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = "HG_HoleGrid"
	folder.Parent = workspace
	local filled = 0
	local holes = {}
	GRID_RAY.FilterDescendantsInstances = { folder }
	for _, r in ipairs(REGIONS) do
		local made = 0
		for x = r.x0, r.x1, 4 do
			for z = r.z0, r.z1, 4 do
				local at = Vector3.new(x, r.y, z)
				local hit = workspace:Raycast(at + Vector3.new(0, 4, 0), Vector3.new(0, -16, 0), GRID_RAY)
				if (not hit or hit.Distance >= 10) and not insideMine(at) then
					table.insert(holes, string.format("%s %.0f,%.0f,%.0f", r.name, x, r.y, z))
					if not walkOnly then
						if slabAt(at, folder, r.name) then
							made += 1
						end
					end
				end
			end
		end
		filled += made
		print(string.format("[Grid] %s y=%.0f holes=%d filled=%d", r.name, r.y, #holes, made))
	end
	local keep = math.min(#holes, 40)
	for i = 1, keep do
		print("[Grid] hole " .. holes[i])
	end
	if #holes > keep then
		print(string.format("[Grid] and %d more holes", #holes - keep))
	end
	print(string.format("[Grid] %d holes found, %d filled with slate", #holes, filled))
	if walkOnly then
		return #holes, filled
	end
	started = true
	return #holes, filled
end

return HoleGrid
