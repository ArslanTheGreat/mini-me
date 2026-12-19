--!nonstrict
-- ServerScriptService/BetaServer/SeamFloor
-- Pass 80: the timber seam had no floor under it. A player placed there fell past -100 and died.
-- This builds a stone floor at the seam only, inside the existing mine, in the rustic palette.

local SeamFloor = {}

local P = {
	slate = Color3.fromRGB(74, 70, 66),
	stone = Color3.fromRGB(96, 90, 84),
	plank = Color3.fromRGB(104, 78, 54),
}
local M = {
	slate = Enum.Material.Slate,
	stone = Enum.Material.Cobblestone,
	wood = Enum.Material.WoodPlanks,
}

local function part(name, cf, size, colour, mat, parent, collide)
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = collide ~= false
	p.CanQuery = collide ~= false
	p.CanTouch = false
	p.Size = size
	p.CFrame = cf
	p.Color = colour
	p.Material = mat
	p.Parent = parent
	return p
end

local function floorParams(exclude): RaycastParams
	local params = RaycastParams.new()
	params.RespectCanCollide = true
	params.IgnoreWater = true
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = exclude or {}
	return params
end

local function seamPart()
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and string.find(d.Name, "Shard") and math.abs(d.Position.Y + 30) < 5 then
			return d
		end
	end
	return nil
end

local function finiteNumber(value)
	if type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge then
		return value
	end
	return nil
end

local started = false

function SeamFloor.start()
	local mapInfo = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Beta_PlaceInfo")
	local mapKey = mapInfo and mapInfo:FindFirstChild("MapKey")
	if mapKey and mapKey:IsA("StringValue") and mapKey.Value ~= "BETA" then
		return
	end
	if started then
		return
	end
	local seam = seamPart()
	if typeof(seam) ~= "Instance" or not seam:IsA("BasePart") then
		print("[Seam] no seam shard found")
		return
	end
	local seamPos = seam.Position
	-- how wide a floor is needed: shoulders, three steps in every direction
	local params = floorParams({ seam.Parent })
	local attr = seam.Parent and seam.Parent:GetAttribute("FloorY")
	if type(attr) ~= "number" or attr ~= attr or attr == math.huge or attr == -math.huge then
		attr = nil
	end
	-- ask BELOW the ceiling: the first ray from above hit the ceiling and put the floor 13 studs too high
	local down = workspace:Raycast(Vector3.new(seamPos.X - 2, seamPos.Y + 2, seamPos.Z), Vector3.new(0, -30, 0), params)
	local existing = if down then down.Position.Y else nil
	local floorTop = if type(attr) == "number" then attr elseif existing then existing else seamPos.Y
	-- the tier floor is already there: do not stack a second colliding slab on top of it
	if existing and math.abs(existing - floorTop) <= 1.0 then
		print(string.format("[Seam] floor at y %.1f already under the seam; no extra slab needed", existing))
		started = true
		return
	end
	local old = workspace:FindFirstChild("HG_SeamFloor")
	if old then
		old:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = "HG_SeamFloor"
	folder.Parent = workspace
	local cx, cz = seamPos.X - 2, seamPos.Z
	-- One solid floor slab, top flush with the tier floor. Everything else is non-colliding trim:
	-- overlapping colliding steps, lips and a landing were thin ledges the player tripped on.
	part("Seam floor", CFrame.new(cx, floorTop - 1.0, cz), Vector3.new(26, 2, 26), P.slate, M.slate, folder, true)
	part("Seam landing", CFrame.new(cx, floorTop - 0.2, cz), Vector3.new(9, 0.4, 9), P.stone, M.stone, folder, false)
	for i = 1, 3 do
		part("Seam step " .. i, CFrame.new(cx + 14 - i * 3.5, floorTop + i * 0.9 - 0.1, cz), Vector3.new(4, 0.3, 5), P.plank, M.wood, folder, false)
	end
	-- a lip so a player can see the near edge, without a colliding wall across the walkway
	for _, off in ipairs({ Vector3.new(0, 0, 13.5), Vector3.new(0, 0, -13.5) }) do
		part("Seam lip", CFrame.new(cx + off.X, floorTop + 0.7, cz + off.Z), Vector3.new(26, 1.4, 1), P.stone, M.stone, folder, false)
	end

	-- check that a player can now stand at the stand point
	local stand = Vector3.new(seamPos.X - 5, floorTop + 4, seamPos.Z)
	local hit = workspace:Raycast(stand, Vector3.new(0, -12, 0), params)
	print(string.format("[Seam] floor at y %.1f (top), stand point ray hits %s at %.1f", floorTop, hit and hit.Instance.Name or "nothing", hit and hit.Distance or -1))
	started = true
end

return SeamFloor
