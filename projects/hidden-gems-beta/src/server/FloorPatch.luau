--!nonstrict
-- ServerScriptService/BetaServer/FloorPatch
-- Pass 81: ground under every point a fall can land on. The seam floor is SeamFloor; this covers
-- the stray spawn pad and the vault walk route from the landing to the vault plinths.

local FloorPatch = {}

local slate = Color3.fromRGB(74, 70, 66)

local function slab(cf, parent)
	if typeof(cf) ~= "CFrame" or typeof(parent) ~= "Instance" then
		return nil
	end
	if cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = "Patch floor"
	p.Anchored = true
	p.CanCollide = true
	p.CanQuery = false
	p.CanTouch = false
	p.Size = Vector3.new(10, 1, 10)
	p.CFrame = cf
	p.Color = slate
	p.Material = Enum.Material.Slate
	p.Parent = parent
	return p
end

local function finiteCoordinate(value: any): boolean
	return type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge
end

local rayParams = RaycastParams.new()
rayParams.FilterType = Enum.RaycastFilterType.Exclude
rayParams.IgnoreWater = true
rayParams.RespectCanCollide = true

local overlapParams = OverlapParams.new()
overlapParams.FilterType = Enum.RaycastFilterType.Exclude
overlapParams.RespectCanCollide = true

-- true when there is solid ground within `reach` under this point
local function hasGround(at: Vector3, reach: number, ignore): boolean
	if typeof(at) ~= "Vector3" or type(reach) ~= "number" or reach ~= reach or reach == math.huge or reach == -math.huge or reach < 0 then
		return false
	end
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return false
	end
	rayParams.FilterDescendantsInstances = { ignore }
	local hit = workspace:Raycast(at + Vector3.new(0, 8, 0), Vector3.new(0, -(8 + reach), 0), rayParams)
	if hit then return true end
	-- Some shipped floors have CanQuery = false, so a ray passes through them. A collision overlap
	-- still sees the floor the player stands on; exclude our own patch folder so slabs do not count.
	overlapParams.FilterDescendantsInstances = { ignore }
	local parts = workspace:GetPartBoundsInBox(
		CFrame.new(at.X, at.Y + 4 - reach / 2, at.Z),
		Vector3.new(2.5, 8 + reach, 2.5),
		overlapParams)
	return #parts > 0
end

local function patch(at: Vector3, folder, made: { number })
	if typeof(at) ~= "Vector3" or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z
		or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return
	end
	if typeof(folder) ~= "Instance" or type(made) ~= "table" then
		return
	end
	if hasGround(at, 12, folder) then
		return
	end
	slab(CFrame.new(at.X, at.Y - 0.5, at.Z), folder)
	made[1] += 1
end

local function line(from: Vector3, to: Vector3, folder, made: { number })
	if typeof(from) ~= "Vector3" or typeof(to) ~= "Vector3" then
		return
	end
	if from.X ~= from.X or from.Y ~= from.Y or from.Z ~= from.Z or to.X ~= to.X or to.Y ~= to.Y or to.Z ~= to.Z
		or math.abs(from.X) == math.huge or math.abs(from.Y) == math.huge or math.abs(from.Z) == math.huge
		or math.abs(to.X) == math.huge or math.abs(to.Y) == math.huge or math.abs(to.Z) == math.huge then
		return
	end
	local delta = to - from
	local steps = math.max(1, math.ceil(delta.Magnitude / 6))
	for i = 0, steps do
		local at = from + delta * (i / steps)
		patch(at, folder, made)
	end
end

local started = false

function FloorPatch.start()
	local mapInfo = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Beta_PlaceInfo")
	local mapKey = mapInfo and mapInfo:FindFirstChild("MapKey")
	if mapKey and mapKey:IsA("StringValue") and mapKey.Value ~= "BETA" then
		return
	end
	if started then
		return
	end
	local old = workspace:FindFirstChild("HG_FloorPatch")
	if old then
		old:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = "HG_FloorPatch"
	folder.Parent = workspace
	local made = { 0 }

	-- 1. the stray spawn pad, where every fall-out used to land
	for _, off in ipairs({ { 0, 0 }, { 8, 0 }, { -8, 0 }, { 0, 8 }, { 0, -8 } }) do
		patch(Vector3.new(4019 + off[1], -116, 409 + off[2]), folder, made)
	end

	-- 2. the vault walk route: from the landing to every vault plinth
	local landing = Vector3.new(4376, -113, 1135)
	patch(landing, folder, made)
	local spots = {}
	local ok, Cards = pcall(function()
		return require(script.Parent:WaitForChild("GirlCards", 5))
	end)
	if ok and type(Cards) == "table" and type(Cards.finds) == "function" then
		local listed, result = pcall(Cards.finds)
		if listed and type(result) == "table" then
			for _, f in ipairs(result) do
				if type(f) == "table" and typeof(f.pos) == "Vector3" then
					local p = f.pos
					if finiteCoordinate(p.X) and finiteCoordinate(p.Y) and finiteCoordinate(p.Z) and p.Y < -60 and p.Z > 1000 then
						table.insert(spots, p)
					end
				end
			end
		end
	end
	table.sort(spots, function(a, b)
		return (a - landing).Magnitude < (b - landing).Magnitude
	end)
	for _, spot in ipairs(spots) do
		line(Vector3.new(landing.X, spot.Y, landing.Z), Vector3.new(spot.X, spot.Y, spot.Z), folder, made)
		patch(spot, folder, made)
	end

	print(string.format("[Patch] %d floor slabs added, %d vault plinths on the route", made[1], #spots))
	started = true
end

return FloorPatch
