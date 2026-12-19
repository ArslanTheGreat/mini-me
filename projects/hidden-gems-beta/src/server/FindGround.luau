--!nonstrict
-- ServerScriptService/BetaServer/FindGround
-- Pass 76: this builds a stone step and lips under existing "Find <id>" plinth parts. GirlCards now
-- builds its own flush 2.8 x 2.8 ground slab and runs after this module, so a normal BETA boot adds
-- no parts here; the step and lips still protect any existing Find plinth parts.

local Ground = {}

local M = Enum.Material
local FIND_PLINTH_LIFT = 0.2
local FIND_GROUND_SIZE = 2.8
local FIND_GROUND_LIFT = 0.7
local FIND_GROUND_HEIGHT = 1.4
local FIND_LIP_W = 0.9
local FIND_LIP_HEIGHT = 1.0
local FIND_LIP_LIFT = 0.5
local FIND_LIP_LEN = 2.6
local FIND_LIP_X = 1.85

local started = false

local overlapParams = OverlapParams.new()
overlapParams.FilterType = Enum.RaycastFilterType.Exclude
overlapParams.RespectCanCollide = true

local function finiteNumber(value: any): boolean
	return type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge
end

-- solid ground inside the band from `top` down `reach` under a point, ignoring our own folder
local function solidGroundAt(at: Vector3, top: number, reach: number, ignore): boolean
	if typeof(at) ~= "Vector3" or not (finiteNumber(at.X) and finiteNumber(at.Y) and finiteNumber(at.Z)) then return false end
	if not finiteNumber(top) or not finiteNumber(reach) or reach <= 0 then return false end
	if type(ignore) ~= "table" then
		ignore = {}
	end
	overlapParams.FilterDescendantsInstances = ignore
	local parts = workspace:GetPartBoundsInBox(
		CFrame.new(at.X, top - reach / 2, at.Z),
		Vector3.new(2.5, reach, 2.5),
		overlapParams)
	for _, p in ipairs(parts) do
		if p:IsA("BasePart") and p.CanCollide then
			return true
		end
	end
	return false
end

function Ground.start()
	if started then
		return
	end
	local old = workspace:FindFirstChild("HG_FindGround")
	if old then
		old:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = "HG_FindGround"
	folder.Parent = workspace

	local plinths = {}
	for _, d in ipairs(workspace:GetChildren()) do
		if d:IsA("BasePart") and string.find(d.Name, "^Find ") and not string.find(d.Name, "^Find ground ") and not string.find(d.Name, "^Find step") and not string.find(d.Name, "^Find lip") then
			table.insert(plinths, d)
		end
	end
	local made = 0
	for i, plinth in ipairs(plinths) do
		local p = plinth.Position
		if not (finiteNumber(p.X) and finiteNumber(p.Y) and finiteNumber(p.Z)) then
			continue
		end
		local step = Instance.new("Part")
		step.Name = "Find step"
		step.Anchored = true
		step.CanCollide = true
		step.CanQuery = false
		step.CanTouch = false
		step.Size = Vector3.new(FIND_GROUND_SIZE, FIND_GROUND_HEIGHT, FIND_GROUND_SIZE)
		step.CFrame = CFrame.new(p.X, p.Y - (FIND_PLINTH_LIFT + FIND_GROUND_LIFT), p.Z)
		step.Color = (i % 2 == 0) and Color3.fromRGB(74, 70, 66) or Color3.fromRGB(88, 82, 76)
		step.Material = M.Slate
		step.Parent = folder
		made += 1
		-- a low rock lip on two sides, so the step reads as a place and not a floating tile
		for _, sx in ipairs({ -1, 1 }) do
			local lip = Instance.new("Part")
			lip.Name = "Find lip"
			lip.Anchored = true
			lip.CanCollide = true
			lip.CanQuery = false
			lip.CanTouch = false
			lip.Size = Vector3.new(FIND_LIP_W, FIND_LIP_HEIGHT, FIND_LIP_LEN)
			lip.CFrame = CFrame.new(p.X + sx * FIND_LIP_X, p.Y - (FIND_PLINTH_LIFT + FIND_LIP_LIFT), p.Z)
			lip.Color = Color3.fromRGB(66, 62, 58)
			lip.Material = M.Slate
			lip.Parent = folder
			made += 1
		end
	end

	-- measure: is there ground within one stud under each plinth?
	local grounded = 0
	for _, plinth in ipairs(plinths) do
		if solidGroundAt(plinth.Position, plinth.Position.Y - 0.4, 1.0, { folder, plinth }) then
			grounded += 1
		end
	end
	print(string.format("[Ground] %d find plinths, %d parts added, %d of %d have ground within one stud",
		#plinths, made, grounded, #plinths))

	-- and the mine floor under the timber seam
	local seam = nil
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and string.find(d.Name, "Shard") and math.abs(d.Position.Y + 30) < 4 then
			seam = d
			break
		end
	end
	if seam then
		local groundedBelow = solidGroundAt(seam.Position, seam.Position.Y + 1, 6, { folder })
		if not groundedBelow then
			local ledge = Instance.new("Part")
			ledge.Name = "Seam ledge"
			ledge.Anchored = true
			ledge.CanCollide = true
			ledge.CanQuery = false
			ledge.CanTouch = false
			ledge.Size = Vector3.new(16, 1.6, 16)
			ledge.CFrame = CFrame.new(seam.Position.X, seam.Position.Y - 6, seam.Position.Z)
			ledge.Color = Color3.fromRGB(70, 66, 62)
			ledge.Material = M.Slate
			ledge.Parent = folder
			print(string.format("[Ground] no floor under the timber seam, so a ledge was added at y %.1f", ledge.Position.Y))
			groundedBelow = solidGroundAt(seam.Position, seam.Position.Y + 1, 7.2, {})
		end
		print(string.format("[Ground] under the timber seam (%.0f, %.0f, %.0f) the floor is %s",
			seam.Position.X, seam.Position.Y, seam.Position.Z,
			groundedBelow and "solid ground within reach" or "still nothing"))
	end
	started = true
end

return Ground
