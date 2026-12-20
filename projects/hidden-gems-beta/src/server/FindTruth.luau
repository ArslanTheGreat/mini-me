--!nonstrict
-- ServerScriptService/BetaServer/FindTruth
-- Pass 78: one source of truth for the find spots. The check in GirlCards fires on `findSpots`, so that
-- list is right. Every plinth is rebuilt on that list, and a plinth that disagrees is hidden, not left
-- in open air.

local M = Enum.Material
local FIND_PLINTH_SIZE = 2.6
local FIND_PLINTH_LIFT = 0.2
local FIND_PLINTH_HEIGHT = 0.4
local FIND_GROUND_SIZE = 2.8
local FIND_GROUND_LIFT = 0.7
local FIND_GROUND_HEIGHT = 1.4
local FIND_CREST_LIFT = 2.4
local FIND_LABEL_LIFT = 3.4
local FIND_RADIUS = 14
local FIND_LIGHT_RANGE = math.sqrt(FIND_RADIUS * FIND_RADIUS + FIND_CREST_LIFT * FIND_CREST_LIFT)
local started = false
local Truth = {}

local function cardsModule()
	local ok, mod = pcall(function()
		return require(script.Parent:WaitForChild("GirlCards", 5))
	end)
	if ok then
		return mod
	end
	return nil
end

local function nearPart(pos, name)
	if typeof(pos) ~= "Vector3" or type(name) ~= "string" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		return nil, math.huge
	end
	local best, bestD = nil, 1e9
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and d.Name == name then
			local dd = (d.Position - pos).Magnitude
			if dd < bestD then
				best, bestD = d, dd
			end
		end
	end
	return best, bestD
end

local function report(label, mod)
	local finds = mod.finds()
	local rows = { string.format("[Find] %s: %d girls", label, #finds) }
	local wrong = 0
	for _, f in ipairs(finds) do
		local part, d = nearPart(f.pos, "Find " .. f.id)
		local which = "check"
		if not part then
			which = "part missing"
			wrong += 1
		elseif d > 4 then
			which = "part is wrong"
			wrong += 1
		end
		table.insert(rows, string.format("[Find]   %s | %s | rank %s | check (%.0f, %.0f, %.0f) | part %s | %.1f studs | %s",
			f.id, f.name, tostring(f.rank or "?"), f.pos.X, f.pos.Y, f.pos.Z,
			part and string.format("(%.0f, %.0f, %.0f)", part.Position.X, part.Position.Y, part.Position.Z) or "none",
			part and d or -1, which))
	end
	print(table.concat(rows, "\n"))
	print(string.format("[Find] %s: %d of %d plinths disagree with the check", label, wrong, #finds))
	return wrong
end

function Truth.start()
	if started then
		return
	end
	local mod = cardsModule()
	if type(mod) ~= "table" or type(mod.finds) ~= "function" then
		print("[Find] GirlCards has no finds() to read")
		return
	end
	started = true
	report("before", mod)

	local old = workspace:FindFirstChild("HG_FindTruth")
	if old then
		old:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = "HG_FindTruth"
	folder.Parent = workspace

	local hidden, built = 0, 0
	for _, f in ipairs(mod.finds()) do
		local pos = f.pos
		-- hide every plinth part with this name that is not where the check fires
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:IsA("BasePart") and d.Name == "Find " .. f.id then
				if (d.Position - pos).Magnitude > 4 then
					d.Transparency = 1
					d.CanCollide = false
					d.CanQuery = false
					d.CanTouch = false
					hidden += 1
				else
					d.CanCollide = false
				end
			end
		end
		-- ground, plinth, crest and label at the point the check fires on
		local step = Instance.new("Part")
		step.Name = "Truth step"
		step.Anchored = true
		step.CanCollide = true
		step.CanQuery = false
		step.CanTouch = false
		step.Size = Vector3.new(FIND_GROUND_SIZE, FIND_GROUND_HEIGHT, FIND_GROUND_SIZE)
		step.CFrame = CFrame.new(pos.X, pos.Y - FIND_GROUND_LIFT, pos.Z)
		step.Color = Color3.fromRGB(74, 70, 66)
		step.Material = M.Slate
		step.Parent = folder
		local plinth = Instance.new("Part")
		plinth.Name = "Truth plinth"
		plinth.Anchored = true
		plinth.CanCollide = false
		plinth.CanQuery = false
		plinth.CanTouch = false
		plinth.Size = Vector3.new(FIND_PLINTH_SIZE, FIND_PLINTH_HEIGHT, FIND_PLINTH_SIZE)
		plinth.CFrame = CFrame.new(pos.X, pos.Y + FIND_PLINTH_LIFT, pos.Z)
		plinth.Color = Color3.fromRGB(132, 126, 116)
		plinth.Material = M.Slate
		plinth.Parent = folder
		local gem = Instance.new("Part")
		gem.Name = "Truth crest"
		gem.Anchored = true
		gem.CanCollide = false
		gem.CanQuery = false
		gem.CanTouch = false
		gem.Size = Vector3.new(0.55, 0.55, 0.55)
		gem.CFrame = CFrame.new(pos.X, pos.Y + FIND_CREST_LIFT, pos.Z) * CFrame.Angles(0, math.rad(45), math.rad(45))
		gem.Color = Color3.fromRGB(240, 226, 190)
		gem.Material = M.Glass
		gem.Parent = folder
		local light = Instance.new("PointLight")
		light.Color = Color3.fromRGB(240, 226, 190)
		light.Brightness = 0.7
		light.Range = FIND_LIGHT_RANGE
		light.Parent = gem
		local billboard = Instance.new("BillboardGui")
		billboard.Name = "Find label"
		billboard.Size = UDim2.fromScale(5, 1.4)
		billboard.StudsOffset = Vector3.new(0, FIND_LABEL_LIFT, 0)
		billboard.MaxDistance = 60
		billboard.LightInfluence = 0
		billboard.Adornee = gem
		billboard.Parent = gem
		local label = Instance.new("TextLabel")
		label.BackgroundTransparency = 1
		label.Size = UDim2.fromScale(1, 1)
		label.Font = Enum.Font.GothamBold
		label.TextScaled = true
		label.TextColor3 = Color3.fromRGB(246, 240, 230)
		label.TextStrokeTransparency = 0.4
		label.Text = f.name .. "  -  " .. tostring(f.rank or "?") .. " " .. tostring(f.rarity or "?")
		label.Parent = billboard
		built += 1
	end
	print(string.format("[Find] rebuilt %d plinths at the check positions, hid %d plinths that disagreed", built, hidden))
end

return Truth
