--!nonstrict
-- ServerScriptService/BetaServer/FallRig
-- Pass 98: a test rig for the fall save, in clean air far from the map, so nothing above or below can lie about a
-- floor. Every part carries the attribute HG_Rig = true and sits under Workspace.HG_FallRig, so one call removes it.

local FallRig = {}

FallRig.AT = Vector3.new(6000, 400, 6000)

local function plate(parent, name, size, position, colour)
	if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(position) ~= "Vector3" or typeof(colour) ~= "Color3" then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = true
	p.CanQuery = true
	p.Size = size
	p.Position = position
	p.Material = Enum.Material.Slate
	p.Color = colour
	p:SetAttribute("HG_Rig", true)
	p.Parent = parent
	return p
end

function FallRig.build(): (Folder, number)
	local old = workspace:FindFirstChild("HG_FallRig")
	if old then
		old:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = "HG_FallRig"
	folder:SetAttribute("HG_Rig", true)
	folder.Parent = workspace

	local base = FallRig.AT
	local slate = Color3.fromRGB(78, 74, 70)
	local post = Color3.fromRGB(120, 96, 62)

	-- two slabs with an 8 stud gap in the middle: 24 wide in x, 24 deep in z, 1 thick
	plate(folder, "SlabWest", Vector3.new(8, 1, 24), base + Vector3.new(-8, 0, 0), slate)
	plate(folder, "SlabEast", Vector3.new(8, 1, 24), base + Vector3.new(8, 0, 0), slate)
	-- the gap between them is x -4..+4, 8 studs wide, and it runs the full 24 in z. Below it is nothing at all.

	-- three pads, 8 studs in from the edges, on the west slab and one on the east
	plate(folder, "Pad1", Vector3.new(4, 0.4, 4), base + Vector3.new(-8, 0.7, -8), post)
	plate(folder, "Pad2", Vector3.new(4, 0.4, 4), base + Vector3.new(-8, 0.7, 0), post)
	plate(folder, "Pad3", Vector3.new(4, 0.4, 4), base + Vector3.new(8, 0.7, 8), post)

	-- a thin lip on the rim so the edge is visible from a distance
	plate(folder, "RimNorth", Vector3.new(24, 0.3, 0.6), base + Vector3.new(0, 0.65, -12), post)

	local n = 0
	for _, d in ipairs(folder:GetChildren()) do
		if d:IsA("BasePart") then
			n += 1
		end
	end
	print(string.format("[Rig] fall rig at %.0f,%.0f,%.0f: %d parts, tagged HG_Rig, gap 8 studs wide in the middle",
		base.X, base.Y, base.Z, n))
	return folder, n
end

local started = false

function FallRig.start()
	local mapInfo = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Beta_PlaceInfo")
	local mapKey = mapInfo and mapInfo:FindFirstChild("MapKey")
	if mapKey and mapKey:IsA("StringValue") and mapKey.Value ~= "BETA" then
		return
	end
	if started then
		return
	end
	started = true
	FallRig.build()
end

return FallRig
