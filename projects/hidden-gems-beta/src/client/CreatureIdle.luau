--!nonstrict
-- StarterPlayerScripts/BetaClient/CreatureIdle (LocalScript built from this module)
-- Pass 68: the seven real creatures breathe, turn a head or crest, and sway a tail, a wing or a leg.
-- Client only, one slow tick, so nothing replicates.

local RunService = game:GetService("RunService")

local TICK = 0.12

local list = {}
local function add(model, name, part, kind, speed, amp)
	if part and part.Anchored then
		table.insert(list, { model = model, name = name, part = part, base = part.CFrame, kind = kind, speed = speed, amp = amp, phase = math.random() * 6 })
	end
end

local function collect()
	list = {}
	local wanted = { CaveBat = 2, GlowMoth = 3, RockBeetle = 1 }
	local seen = {}
	for _, m in ipairs(workspace:GetDescendants()) do
		if m:IsA("Model") and wanted[m.Name] then
			seen[m.Name] = (seen[m.Name] or 0) + 1
			local body = pcall(function() return m:FindFirstChild("Body") or m:FindFirstChild("Torso") end) and (m:FindFirstChild("Body") or m:FindFirstChild("Torso")) or pcall(function() return m:FindFirstChild("Shell") or m:FindFirstChild("Torso") end) and (m:FindFirstChild("Shell") or m:FindFirstChild("Torso")) or m.PrimaryPart
			-- breathing: a small scale on the torso
			if body then
				table.insert(list, { model = m, name = m.Name, part = body, base = body.CFrame, baseSize = body.Size, kind = "breathe", speed = 0.8, amp = 0.03, phase = math.random() * 6 })
			end
			-- head or crest turn
			for _, d in ipairs(m:GetDescendants()) do
				if d:IsA("Motor6D") and d.Name == "HeadTurn" then
					table.insert(list, { model = m, name = m.Name, joint = d, base = d.Transform, kind = "neckt", speed = 0.35, amp = math.rad(14), phase = math.random() * 6 })
					break
				end
			end
			-- tail, wing or leg sway
			local sway = pcall(function() return m:FindFirstChild("Wing") or m:FindFirstChild("Torso") end) and (m:FindFirstChild("Wing") or m:FindFirstChild("Torso")) or pcall(function() return m:FindFirstChild("Antenna") or m:FindFirstChild("Torso") end) and (m:FindFirstChild("Antenna") or m:FindFirstChild("Torso")) or pcall(function() return m:FindFirstChild("Leg") or m:FindFirstChild("Torso") end) and (m:FindFirstChild("Leg") or m:FindFirstChild("Torso"))
			if sway then
				add(m, m.Name, sway, "sway", 1.1, math.rad(16))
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
	local groups = { CaveBat = 0, GlowMoth = 0, RockBeetle = 0, Mundane_Lion = 0 }
	for _, c in ipairs(list) do
		groups[c.name] = (groups[c.name] or 0) + 1
	end
	for _, name in ipairs({ "CaveBat", "GlowMoth", "RockBeetle", "Mundane_Lion" }) do
		print(string.format("[Creatures] %s in %s: %s", name, "VillageCavern", groups[name] and (groups[name] .. " motions") or "none"))
	end
	local kinds = {}
	for _, c in ipairs(list) do
		kinds[c.name] = kinds[c.name] or {}
		table.insert(kinds[c.name], c.kind)
	end
	for _, name in ipairs({ "CaveBat", "GlowMoth", "RockBeetle", "Mundane_Lion" }) do
		if kinds[name] then
			print(string.format("[Creatures] %s: %s", name, table.concat(kinds[name], ", ")))
		end
	end
	print(string.format("[Creatures] idle motions: %d on %d models", #list, 7))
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
local wantedModels = { CaveBat = true, GlowMoth = true, RockBeetle = true, Mundane_Lion = true }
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
	if d:IsA("Model") and wantedModels[d.Name] then
		recollectSoon()
	end
end)

task.spawn(function()
	task.wait(4)
	collect()
end)

_G.HG_CREATURE_RECOLL = collect
