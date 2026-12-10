-- ServerScriptService/BetaServer/Nodes  [ModuleScript]  enabled=True
-- Builds the 12 Sunlit Ledge nodes once, from the map itself.
-- Placement uses a fixed seed, so every server and every Studio session gets the same nodes.

local Config = require(game:GetService('ReplicatedStorage').Shared.Config)

local Nodes = {}

local AREA = Config.nodeArea
local rng = Random.new(20261210)

local function floorPoints()
	local params = RaycastParams.new()
	params.IgnoreWater = true
	local points = {}
	local x = AREA.min.X + 12
	while x <= AREA.max.X - 12 do
		local z = AREA.min.Z + 12
		while z <= AREA.max.Z - 12 do
			local hit = workspace:Raycast(Vector3.new(x, AREA.max.Y + 30, z), Vector3.new(0, -(AREA.max.Y - AREA.min.Y) - 120, 0), params)
			if hit and hit.Normal.Y > 0.92 then
				table.insert(points, { pos = hit.Position, part = hit.Instance })
			end
			z += 9
		end
		x += 9
	end
	return points
end

local function spaced(candidates, chosen, spacing)
	for _, point in ipairs(candidates) do
		local clear = true
		for _, other in ipairs(chosen) do
			if (point.pos - other.pos).Magnitude < spacing then clear = false break end
		end
		if clear then
			return point
		end
	end
	return nil
end

local function buildCrystal(kind, pos, index)
	local def = Config.nodes[kind]
	local color = Config.nodeColors[kind]
	local model = Instance.new('Model')
	model.Name = string.upper(string.sub(kind, 1, 1)) .. string.sub(kind, 2) .. '_' .. index

	local count = if kind == 'seam' then 6 elseif kind == 'tier2' then 5 else 4
	for i = 1, count do
		local part = Instance.new('Part')
		part.Size = Vector3.new(rng:NextNumber(1.4, 2.6), rng:NextNumber(4, 8), rng:NextNumber(1.4, 2.6))
		part.Material = Enum.Material.Glass
		part.Color = color
		part.Transparency = 0.25
		part.Anchored = true
		part.CanCollide = true
		part.CastShadow = true
		part.TopSurface = Enum.SurfaceType.Smooth
		part.BottomSurface = Enum.SurfaceType.Smooth
		part.CFrame = CFrame.new(pos + Vector3.new(rng:NextNumber(-2.4, 2.4), part.Size.Y / 2 - 0.4, rng:NextNumber(-2.4, 2.4))) * CFrame.Angles(math.rad(rng:NextNumber(-18, 18)), math.rad(rng:NextNumber(0, 360)), math.rad(rng:NextNumber(-18, 18)))
		part.Parent = model
	end

	local glow = Instance.new('PointLight')
	glow.Color = color
	glow.Range = 14
	glow.Brightness = 1.2
	glow.Parent = model:FindFirstChildWhichIsA('BasePart') or model

	local prompt = Instance.new('ProximityPrompt')
	prompt.ActionText = 'Mine'
	prompt.ObjectText = 'Core seam'
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 11
	prompt.RequiresLineOfSight = false
	prompt.Parent = model

	model:SetAttribute('Kind', kind)
	model:SetAttribute('Hits', def.hits)
	model:SetAttribute('Regrow', def.regrow)
	model:SetAttribute('Pick', def.pick)
	model:SetAttribute('Spent', false)
	model:SetAttribute('Linked', def.linked or 1)
	model.PrimaryPart = model:FindFirstChildWhichIsA('BasePart')
	model:PivotTo(CFrame.new(pos))
	return model
end

function Nodes.build()
	local existing = workspace:FindFirstChild('BETA_Nodes')
	if existing then existing:Destroy() end
	local holder = Instance.new('Folder')
	holder.Name = 'BETA_Nodes'

	local candidates = floorPoints()
	local chosen = {}
	local index = 0
	for _, row in ipairs(Config.nodeLayout) do
		for _ = 1, row.count do
			local spot = spaced(candidates, chosen, 26)
			if spot then
				table.insert(chosen, spot)
				index += 1
				local model = buildCrystal(row.kind, spot.pos, index)
				model.Parent = holder
			end
		end
	end

	holder.Parent = workspace
	return #holder:GetChildren(), #candidates
end

return Nodes
