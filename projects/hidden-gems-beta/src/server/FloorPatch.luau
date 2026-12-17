--!nonstrict
-- ServerScriptService/BetaServer/FloorPatch
-- Pass 81: ground under every point a fall can land on. The seam floor is SeamFloor; this covers
-- the stray spawn pad and the vault walk route from the landing to the vault plinths.

local FloorPatch = {}

local slate = Color3.fromRGB(74, 70, 66)

local function floorParams(): RaycastParams
	local params = RaycastParams.new()
	params.RespectCanCollide = true
	return params
end

local FLOOR_RAY = floorParams()

local function slab(cf, parent)
	local p = Instance.new("Part")
	p.Name = "Patch floor"
	p.Anchored = true
	p.CanCollide = true
	p.CanQuery = true
	p.CanTouch = false
	p.Size = Vector3.new(10, 1, 10)
	p.CFrame = cf
	p.Color = slate
	p.Material = Enum.Material.Slate
	p.Parent = parent
	return p
end

-- true when there is solid ground within `reach` under this point
local function hasGround(at: Vector3, reach: number): boolean
	local hit = workspace:Raycast(at + Vector3.new(0, 8, 0), Vector3.new(0, -(8 + reach), 0), FLOOR_RAY)
	return hit ~= nil
end

local function patch(at: Vector3, folder, made: { number })
	if hasGround(at, 12) then
		return
	end
	slab(CFrame.new(at.X, at.Y - 0.5, at.Z), folder)
	made[1] += 1
end

local function line(from: Vector3, to: Vector3, folder, made: { number })
	local delta = to - from
	local steps = math.max(1, math.ceil(delta.Magnitude / 6))
	for i = 0, steps do
		local at = from + delta * (i / steps)
		patch(at, folder, made)
	end
end

local started = false

function FloorPatch.start()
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
	-- Pass 17 walk-around: the old landing (4376, -113, 1135) sat in the pocket behind the east pack
	-- stones (x 4372.7..4375.3, z 1135.3..1138.7) and the east wall, so a rescued player could not walk
	-- out to the arena. The landing is now on the clear vault floor at the stair foot, 6 studs west of the
	-- narrow prop at (4360, 1119) so the straight walk north to the arena is clear.
	local landing = Vector3.new(4354, -113, 1112)
	patch(landing, folder, made)
	local spots = {}
	local ok, Cards = pcall(function()
		return require(script.Parent:WaitForChild("GirlCards"))
	end)
	local found = {}
	if ok and type(Cards) == "table" and type(Cards.finds) == "function" then
		local okFinds, listed = pcall(Cards.finds)
		if okFinds and type(listed) == "table" then
			found = listed
		end
	end
	for _, f in ipairs(found) do
		if type(f) == "table" and typeof(f.pos) == "Vector3"
			and f.pos.X == f.pos.X and f.pos.Y == f.pos.Y and f.pos.Z == f.pos.Z
			and math.abs(f.pos.X) ~= math.huge and math.abs(f.pos.Y) ~= math.huge and math.abs(f.pos.Z) ~= math.huge then
			if f.pos.Y < -60 and f.pos.Z > 1000 then
				table.insert(spots, f.pos)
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
