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

local function part(name, cf, size, colour, mat, parent)
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = true
	p.CanQuery = false
	p.CanTouch = false
	p.Size = size
	p.CFrame = cf
	p.Color = colour
	p.Material = mat
	p.Parent = parent
	return p
end

local function seamPart()
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and string.find(d.Name, "Shard") and math.abs(d.Position.Y + 30) < 5 then
			return d
		end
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
	if not seam then
		print("[Seam] no seam shard found")
		return
	end
	local seamPos = seam.Position
	local old = workspace:FindFirstChild("HG_SeamFloor")
	if old then
		old:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = "HG_SeamFloor"
	folder.Parent = workspace

	-- how wide a floor is needed: shoulders, three steps in every direction
	local floorY = seamPos.Y - 1.0
	-- ask BELOW the ceiling: the first ray from above hit the ceiling and put the floor 13 studs too high
	local down = workspace:Raycast(Vector3.new(seamPos.X - 2, seamPos.Y + 2, seamPos.Z), Vector3.new(0, -30, 0))
	if down then
		floorY = down.Position.Y - 0.2
	end
	local cx, cz = seamPos.X - 2, seamPos.Z
	part("Seam floor", CFrame.new(cx, floorY, cz), Vector3.new(26, 2, 26), P.slate, M.slate, folder)
	part("Seam landing", CFrame.new(cx, floorY + 1.0, cz), Vector3.new(9, 0.4, 9), P.stone, M.stone, folder)
	for i = 1, 3 do
		part("Seam step " .. i, CFrame.new(cx + 14 - i * 3.5, floorY + i * 0.9, cz), Vector3.new(4, 0.3, 5), P.plank, M.wood, folder)
	end
	-- a lip so a player cannot run straight off the near edge
	for _, off in ipairs({ Vector3.new(0, 0, 13.5), Vector3.new(0, 0, -13.5) }) do
		part("Seam lip", CFrame.new(cx + off.X, floorY + 1.4, cz + off.Z), Vector3.new(26, 1.4, 1), P.stone, M.stone, folder)
	end

	-- check that a player can now stand at the stand point
	local stand = Vector3.new(seamPos.X - 5, floorY + 4, seamPos.Z)
	local hit = workspace:Raycast(stand, Vector3.new(0, -12, 0))
	print(string.format("[Seam] floor at y %.1f, stand point ray hits %s at %.1f", floorY, hit and hit.Instance.Name or "nothing", hit and hit.Distance or -1))
	started = true
end

return SeamFloor
