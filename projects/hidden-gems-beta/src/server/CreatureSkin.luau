--!nonstrict
-- ServerScriptService/BetaServer/CreatureSkin
-- Pass 57: every cave creature gets the palette, warm or cold glowing eyes, and a second motion
-- (a crest sway plus an eye pulse) on top of the walk or hover it already has.
-- It watches for new spawns, so a creature that respawns is dressed at once.

local RunService = game:GetService("RunService")

local Skin = {}

local P = {
	timberDark = Color3.fromRGB(96, 70, 48),
	timberMid = Color3.fromRGB(126, 94, 64),
	stoneGrey = Color3.fromRGB(132, 130, 124),
	stoneWarm = Color3.fromRGB(130, 116, 96),
	rust = Color3.fromRGB(124, 84, 58),
	copper = Color3.fromRGB(160, 104, 66),
	brass = Color3.fromRGB(150, 118, 68),
	moss = Color3.fromRGB(96, 124, 78),
	shadow = Color3.fromRGB(38, 34, 40),
	warm = Color3.fromRGB(200, 140, 80),
	cold = Color3.fromRGB(88, 160, 165),
}

-- kind = { body, trim, eye, where }
local KINDS = {
	beetle = { P.stoneGrey, P.rust, P.warm, "timber workings, floor" },
	moth = { P.stoneWarm, P.brass, P.warm, "timber workings, in the air" },
	crab = { P.rust, P.stoneGrey, P.cold, "dark workings, floor" },
	worm = { P.moss, P.timberDark, P.warm, "dark workings, tunnel floor" },
	bat = { P.shadow, P.copper, P.cold, "vault workings, ceiling" },
}

local crests = {}
local started = false

local function closest(base, options)
	local best, bestD = options[1], 1e9
	for _, c in ipairs(options) do
		local d = (base.R - c.R) ^ 2 + (base.G - c.G) ^ 2 + (base.B - c.B) ^ 2
		if d < bestD then
			bestD = d
			best = c
		end
	end
	return best
end

local function dress(model, kind)
	if model:GetAttribute("Skinned") then
		return
	end
	local set = KINDS[kind]
	if not set then
		return
	end
	model:SetAttribute("Skinned", true)
	local body, trim, eye = set[1], set[2], set[3]
	local top = -1e9
	local topPart = nil
	local eyes = 0
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") then
			local n = string.lower(d.Name)
			if string.find(n, "eye") then
				d.Color = eye
				d.Material = Enum.Material.Neon
				eyes += 1
			elseif string.find(n, "gem") or string.find(n, "crystal") then
				d.Color = trim
				d.Material = Enum.Material.Glass
			elseif string.find(n, "shell") or string.find(n, "carapace") or string.find(n, "back") then
				d.Color = trim
				d.Material = Enum.Material.Slate
			else
				-- body parts move toward the nearest palette colour, so the creature sits in the world
				d.Color = closest(d.Color, { body, trim, P.stoneGrey, P.stoneWarm, P.timberDark })
				d.Material = if d.Size.Y > d.Size.X then Enum.Material.WoodPlanks else Enum.Material.Slate
			end
			if d.Position.Y > top then
				top = d.Position.Y
				topPart = d
			end
		end
	end
	-- a crest on the back: the second motion a player can see
	if topPart then
		local crest = Instance.new("Part")
		crest.Name = "Crest"
		crest.Size = Vector3.new(0.12, 0.8, 0.5)
		crest.Color = trim
		crest.Material = Enum.Material.CorrodedMetal
		crest.Anchored = false
		crest.CanCollide = false
		crest.CanQuery = false
		crest.CanTouch = false
		crest.CastShadow = false
		crest.Massless = true
		crest.CFrame = CFrame.new(topPart.Position + Vector3.new(0, topPart.Size.Y / 2 + 0.35, 0))
		crest.Parent = model
		local weld = Instance.new("Weld")
		weld.Part0 = topPart
		weld.Part1 = crest
		weld.C0 = CFrame.new(0, topPart.Size.Y / 2 + 0.35, 0)
		weld.Parent = crest
		local light = Instance.new("PointLight")
		light.Color = eye
		light.Brightness = 0.7
		light.Range = 6
		light.Shadows = false
		light.Parent = crest
		table.insert(crests, { weld = weld, base = weld.C0, light = light, phase = math.random() * 6.28 })
	end
	print(string.format("[Creature] %s skinned: body %s, trim %s, eyes %s (%d eye parts), lives %s, second motion crest+eye pulse",
		kind, tostring(body), tostring(trim), tostring(eye), eyes, set[4]))
end

local function scan()
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d:GetAttribute("Kind") and d:GetAttribute("MaxHP") and not d:FindFirstChildOfClass("Humanoid") then
			dress(d, d:GetAttribute("Kind"))
		end
	end
end

function Skin.start()
	-- Pass 11 round 5: a second start returns the crest count instead of adding a second watcher
	-- and a second Heartbeat loop on the same crests.
	if started then
		return #crests
	end
	started = true
	scan()
	workspace.DescendantAdded:Connect(function(d)
		if d:IsA("Model") and d:GetAttribute("Kind") and d:GetAttribute("MaxHP") and not d:FindFirstChildOfClass("Humanoid") then
			task.delay(0.2, function()
				if d.Parent then
					dress(d, d:GetAttribute("Kind"))
				end
			end)
		end
	end)
	local t0 = os.clock()
	RunService.Heartbeat:Connect(function()
		local t = os.clock() - t0
		for index = #crests, 1, -1 do
			local c = crests[index]
			if c.weld and c.weld.Parent then
				c.weld.C0 = c.base * CFrame.Angles(math.sin(t * 1.7 + c.phase) * 0.35, 0, math.sin(t * 1.1 + c.phase) * 0.2)
				c.light.Brightness = 0.55 + 0.25 * math.sin(t * 2.3 + c.phase)
			else
				table.remove(crests, index)
			end
		end
	end)
	print(string.format("[Creature] %d crests moving, %d kinds in the palette", #crests, 5))
end

return Skin
