--!nonstrict
-- StarterPlayerScripts/BetaClient/CreatureIdle (LocalScript built from this module)
-- Pass 68: the seven real creatures breathe, turn a head or crest, and sway a tail, a wing or a leg.
-- Client only, one slow tick, so nothing replicates.

local RunService = game:GetService("RunService")

local TICK = 0.12

-- Pass 5 round 10: find a creature by its Kind attribute or by a suffix of its name, so prefixed
-- W02/W03 models (HG_Creature_W02_02_moth) and Kind models (Kind = "crab") idle like BETA's four.
local KIND_ALIASES = {
	bat = "CaveBat", cavebat = "CaveBat",
	-- Pass 7 round 10: the moth uses LanternMoth, the same kind name as CreatureLife and CreatureShells.
	moth = "LanternMoth", glowmoth = "LanternMoth", lanternmoth = "LanternMoth",
	-- Pass 6 round 5: beetle and grub use the same GeodeGrub kind as CreatureLife. RockBeetle is
	-- the BETA model name for this creature, not a second kind.
	beetle = "GeodeGrub", rockbeetle = "GeodeGrub", grub = "GeodeGrub", geodegrub = "GeodeGrub",
	crab = "CaveCrab", cavecrab = "CaveCrab", crystalcrab = "CaveCrab",
	skitter = "SandSkitter", sandskitter = "SandSkitter",
}
local function slug(text): string
	return string.gsub(string.lower(tostring(text)), "[%s_%-]", "")
end
local function creatureKind(model): string?
	local attr = model:GetAttribute("Kind")
	if type(attr) == "string" then
		local found = KIND_ALIASES[slug(attr)]
		if found then
			return found
		end
	end
	local name = slug(model.Name)
	if KIND_ALIASES[name] then
		return KIND_ALIASES[name]
	end
	local best, longest = nil, 0
	for alias, kind in pairs(KIND_ALIASES) do
		if #alias > longest and string.sub(name, -#alias) == alias then
			best, longest = kind, #alias
		end
	end
	return best
end

local list = {}
local function add(model, name, part, kind, speed, amp)
	if part and part.Anchored then
		table.insert(list, { model = model, name = name, part = part, base = part.CFrame, kind = kind, speed = speed, amp = amp, phase = math.random() * 6 })
	end
end

local function collect()
	list = {}
	for _, m in ipairs(workspace:GetDescendants()) do
		if m:IsA("Model") and m.Name ~= "Mundane_Lion" then
			local kind = creatureKind(m)
			if kind then
				local body = pcall(function() return m:FindFirstChild("Body") or m:FindFirstChild("Torso") end) and (m:FindFirstChild("Body") or m:FindFirstChild("Torso")) or pcall(function() return m:FindFirstChild("Shell") or m:FindFirstChild("Torso") end) and (m:FindFirstChild("Shell") or m:FindFirstChild("Torso")) or m.PrimaryPart
				-- breathing: a small scale on the torso
				if body then
					table.insert(list, { model = m, name = kind, part = body, base = body.CFrame, baseSize = body.Size, kind = "breathe", speed = 0.8, amp = 0.03, phase = math.random() * 6 })
				end
				-- head or crest turn
				for _, d in ipairs(m:GetDescendants()) do
					if d:IsA("Motor6D") and d.Name == "HeadTurn" then
						table.insert(list, { model = m, name = kind, joint = d, base = d.Transform, kind = "neckt", speed = 0.35, amp = math.rad(14), phase = math.random() * 6 })
						break
					end
				end
				-- tail, wing or leg sway
				local sway = pcall(function() return m:FindFirstChild("Wing") or m:FindFirstChild("Torso") end) and (m:FindFirstChild("Wing") or m:FindFirstChild("Torso")) or pcall(function() return m:FindFirstChild("Antenna") or m:FindFirstChild("Torso") end) and (m:FindFirstChild("Antenna") or m:FindFirstChild("Torso")) or pcall(function() return m:FindFirstChild("Leg") or m:FindFirstChild("Torso") end) and (m:FindFirstChild("Leg") or m:FindFirstChild("Torso"))
				if sway then
					add(m, kind, sway, "sway", 1.1, math.rad(16))
				end
			end
		end
	end
	-- the lion: a head turn and a leg sway on its arms
	local lion = workspace:FindFirstChild("Mundane_Lion")
	if lion then
		local body = pcall(function() return lion:FindFirstChild("Torso") end) and lion:FindFirstChild("Torso") or pcall(function() return lion:FindFirstChild("HumanoidRootPart") or lion:FindFirstChild("Torso") end) and (lion:FindFirstChild("HumanoidRootPart") or lion:FindFirstChild("Torso"))
		if body then
			table.insert(list, { model = lion, name = lion.Name, part = body, base = body.CFrame, baseSize = body.Size, kind = "breathe", speed = 0.7, amp = 0.03, phase = 1 })
		end
		for _, d in ipairs(lion:GetDescendants()) do
			if d:IsA("Motor6D") and d.Name == "HeadTurn" then
				table.insert(list, { model = lion, name = lion.Name, joint = d, base = d.Transform, kind = "neckt", speed = 0.3, amp = math.rad(12), phase = 2 })
				break
			end
		end
		add(lion, lion.Name, pcall(function() return lion:FindFirstChild("RightUpperArm") or lion:FindFirstChild("Torso") end) and (lion:FindFirstChild("RightUpperArm") or lion:FindFirstChild("Torso")), "sway", 0.9, math.rad(10))
	end
	local names = { "CaveBat", "LanternMoth", "CaveCrab", "SandSkitter", "GeodeGrub", "Mundane_Lion" }
	local groups = {}
	for _, name in ipairs(names) do
		groups[name] = 0
	end
	for _, c in ipairs(list) do
		groups[c.name] = (groups[c.name] or 0) + 1
	end
	for _, name in ipairs(names) do
		local grouped = groups[name] or 0
		print(string.format("[Creatures] %s in %s: %s", name, "VillageCavern", if grouped > 0 then grouped .. " motions" else "none"))
	end
	local kinds = {}
	for _, c in ipairs(list) do
		kinds[c.name] = kinds[c.name] or {}
		table.insert(kinds[c.name], c.kind)
	end
	for _, name in ipairs(names) do
		if kinds[name] then
			print(string.format("[Creatures] %s: %s", name, table.concat(kinds[name], ", ")))
		end
	end
	local modelCount = 0
	local modelSet = {}
	for _, c in ipairs(list) do
		if not modelSet[c.model] then
			modelSet[c.model] = true
			modelCount += 1
		end
	end
	print(string.format("[Creatures] idle motions: %d on %d models", #list, modelCount))
end

local acc = 0
RunService.Heartbeat:Connect(function(dt)
	acc += dt
	if acc < TICK then
		return
	end
	acc -= TICK
	for _, c in ipairs(list) do
		if c.part and c.part.Parent then
			local s = math.sin(os.clock() * c.speed + c.phase)
			if c.kind == "neckt" and c.joint and c.joint.Parent then
				c.joint.Transform = c.base * CFrame.Angles(0, s * c.amp, 0)
			elseif c.kind == "breathe" and c.baseSize then
				c.part.Size = c.baseSize * (1 + s * c.amp)
			elseif c.kind == "turn" or c.kind == "sway" then
				-- relative to the model pivot, not to a frozen CFrame: CreatureLife walks the model on the server,
				-- and a frozen base would snap the body back to where it was collected
				if not c.offset then
					c.offset = c.model:GetPivot():ToObjectSpace(c.part.CFrame)
				end
				local turn = if c.kind == "turn" then CFrame.Angles(0, s * c.amp, 0) else CFrame.Angles(0, 0, s * c.amp)
				c.part.CFrame = c.model:GetPivot() * c.offset * turn
			end
		end
	end
end)

-- Pass 169: collect once at startup, then only when a wanted creature model arrives. The old 8 s full
-- rescan walked all workspace descendants over and over for no change.
local pendingCollect = false
local function recollectSoon()
	if pendingCollect then
		return
	end
	pendingCollect = true
	task.defer(function()
		task.wait(0.2)
		pendingCollect = false
		collect()
	end)
end
workspace.DescendantAdded:Connect(function(d)
	if d:IsA("Model") and (d.Name == "Mundane_Lion" or creatureKind(d)) then
		recollectSoon()
	end
end)

task.spawn(function()
	task.wait(4)
	collect()
end)

_G.HG_CREATURE_RECOLL = collect
