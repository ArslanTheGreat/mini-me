--!nonstrict
-- StarterPlayerScripts/BetaClient/WorldMotionClient
-- Pass 65: the world moves, calmly and cheaply. Water drips, canopies and moss sway, banners and ropes
-- lean, flames flicker in size and light, and the cast breathes and turns its head. Everything runs on
-- one slow tick on the client, so nothing is sent over the network.

local RunService = game:GetService("RunService")

local TICK = 0.12 -- about eight updates a second
local moving = {} -- { part, base, kind, phase, amp }
-- Pass 11 round 11: one entry per part. DescendantAdded and the delayed collect() can both reach a
-- part that streamed in during the first 3 s, so the seen map keeps it to one moving row and one cap.
local seen = setmetatable({}, { __mode = "k" })
local counts = {}
local cast = {}
local creatures = {}

local function add(part, kind, amp)
	if seen[part] then
		return
	end
	seen[part] = true
	table.insert(moving, {
		part = part,
		base = part.CFrame,
		kind = kind,
		phase = math.random() * math.pi * 2,
		amp = amp or 1,
		size = part.Size,
	})
	counts[kind] = (counts[kind] or 0) + 1
end

local function areaOf(pos)
	if pos.Y < -60 then
		return "deep mine"
	elseif pos.Y < 0 then
		return "mine"
	elseif pos.X > 4090 and pos.Y > 20 then
		return "climb"
	elseif pos.Z > 860 then
		return "street"
	else
		return "plaza"
	end
end

local areaCounts = {}
local function note(pos)
	local a = areaOf(pos)
	areaCounts[a] = (areaCounts[a] or 0) + 1
end

local CAPS = { water = 26, wind = 70, fire = 40, cast = 24 }
local used = { water = 0, wind = 0, fire = 0, cast = 0 }
-- a share per area, so the street is not starved by parts deep in the mine
local AREA_CAP = 22
local areaUsed = {}

local function want(kind, pos)
	if used[kind] >= CAPS[kind] then
		return false
	end
	local a = areaOf(pos)
	if kind ~= "cast" and (areaUsed[a] or 0) >= AREA_CAP then
		return false
	end
	areaUsed[a] = (areaUsed[a] or 0) + 1
	used[kind] += 1
	return true
end

-- Pass 169: one pass for parts and creatures, and streaming parts are added one at a time by
-- DescendantAdded instead of a repeat full scan.
-- Pass 169: one owner per moving part. WorldMotion owns whole plant models and its WorldFX parts, so
-- wind parts inside a plant model and any WorldFX part are skipped here; creature models belong to
-- CreatureIdle, so their Head parts are not turned here either.
local CREATURE_WORDS = { "bat", "moth", "beetle", "lion" }
local PLANT_WORDS = { "tree", "bush", "vine", "grass", "fern", "hedge", "bloom", "shrub", "flower" }

local function underPlantModel(part: Instance): boolean
	local p = part.Parent
	while p and p ~= workspace do
		if p:IsA("Model") then
			local lower = string.lower(p.Name)
			for _, w in ipairs(PLANT_WORDS) do
				if string.find(lower, w, 1, true) then
					return true
				end
			end
		end
		p = p.Parent
	end
	return false
end

local function isCreatureModel(model: Instance): boolean
	local lower = string.lower(model.Name)
	for _, word in ipairs(CREATURE_WORDS) do
		if string.find(lower, word, 1, true) then
			return true
		end
	end
	return false
end

local function inOwnFX(part: Instance): boolean
	local fx = workspace:FindFirstChild("WorldFX")
	return fx ~= nil and part:IsDescendantOf(fx)
end

local function underHumanoidRig(part: Instance): boolean
	local p = part.Parent
	while p and p ~= workspace do
		if p:IsA("Model") and p:FindFirstChildOfClass("Humanoid") then
			return true
		end
		p = p.Parent
	end
	return false
end

local function addPart(d)
	if not d:IsA("BasePart") then
		return
	end
	if seen[d] then
		return
	end
	if inOwnFX(d) then
		return
	end
	-- HL round 1 fix: a tool or accessory welded to a rig (BETA_Pick has a part named "Head") must
	-- never be treated as a townsperson head: writing its CFrame pins the rig to one spot.
	if underHumanoidRig(d) then
		return
	end
	local n = string.lower(d.Name)
	if (string.find(n, "fall") or string.find(n, "cascade") or string.find(n, "water")) and want("water", d.Position) then
		add(d, "water", 0.6)
		note(d.Position)
	elseif (string.find(n, "crown plate") or string.find(n, "canopy layer") or string.find(n, "hanging moss")
		or string.find(n, "banner") or string.find(n, "rope")) and not underPlantModel(d) and want("wind", d.Position) then
		add(d, "wind", 1)
		note(d.Position)
	elseif (string.find(n, "flame") or string.find(n, "brazier") or string.find(n, "cage lamp")) and want("fire", d.Position) then
		add(d, "fire", 1)
		note(d.Position)
	elseif (d.Name == "Head" or d.Name == "Head ") and d.Parent and d.Parent:IsA("Model") and d.Anchored
		-- Humanoid rigs own their parts. Writing Head.CFrame on a player or NPC rig pins the Head
		-- to the CFrame saved at collect time and drags the whole character back to spawn.
		and not d.Parent:FindFirstChildOfClass("Humanoid")
		and not isCreatureModel(d.Parent) and want("cast", d.Position) then
		add(d, "cast", 1)
		note(d.Position)
	end
end

local function collect()
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") then
			addPart(d)
		elseif d:IsA("Model") and d:FindFirstChildOfClass("Humanoid") and not string.find(d.Name, "Person_") then
			local root = d:FindFirstChild("HumanoidRootPart") or d:FindFirstChild("Head") or d.PrimaryPart
			if root and root:IsA("BasePart") and root.Anchored then
				table.insert(creatures, { part = root, model = d, offset = d:GetPivot():ToObjectSpace(root.CFrame), phase = math.random() * 6 })
			end
		end
	end
end
workspace.DescendantAdded:Connect(function(d)
	if d:IsA("BasePart") then
		addPart(d)
	end
end)

local function tick(t)
	for i = #moving, 1, -1 do
		local m = moving[i]
		local p = m.part
		if not p.Parent then
			seen[p] = nil
			counts[m.kind] = math.max(0, (counts[m.kind] or 1) - 1)
			table.remove(moving, i)
		else
			local s = math.sin(t * 0.9 + m.phase)
			if m.kind == "water" then
				p.CFrame = m.base * CFrame.new(0, s * 0.12 * m.amp, 0)
			elseif m.kind == "wind" then
				p.CFrame = m.base * CFrame.Angles(math.rad(s * 1.6 * m.amp), 0, math.rad(math.cos(t * 0.7 + m.phase) * 1.4 * m.amp))
			elseif m.kind == "fire" then
				local f = 1 + math.sin(t * 7 + m.phase) * 0.08 + math.sin(t * 13 + m.phase * 2) * 0.05
				p.CFrame = m.base * CFrame.new(0, (f - 1) * 0.3, 0)
				p.Size = m.size * f
				local light = p:FindFirstChildWhichIsA("PointLight")
				if light then
					light.Brightness = 0.9 + math.sin(t * 9 + m.phase) * 0.25
				end
			elseif m.kind == "cast" then
				p.CFrame = m.base * CFrame.Angles(0, math.rad(s * 7 * m.amp), 0)
			end
		end
	end
end


-- ---------------------------------------------------------------- the cast
-- Nine townsfolk, each with a work loop on the same slow tick. The arms are driven through their
-- Motor6D transforms, so nothing fights the rig and nothing is sent over the network.

local ROLE = {
	smith = { joint = "Right Shoulder", amp = 0.55, speed = 3.2 },
	fisher = { joint = "Left Shoulder", amp = 0.4, speed = 1.6 },
	well_keeper = { joint = "Left Shoulder", amp = 0.3, speed = 1.2 },
	shopkeeper = { joint = "Right Shoulder", amp = 0.25, speed = 1.0 },
	sweeper = { joint = "Right Shoulder", amp = 0.45, speed = 2.0 },
	queue_one = { joint = "Right Shoulder", amp = 0.15, speed = 0.8 },
	queue_two = { joint = "Left Shoulder", amp = 0.15, speed = 0.7 },
	walker_one = { joint = "Right Shoulder", amp = 0.35, speed = 1.4 },
	walker_two = { joint = "Left Shoulder", amp = 0.35, speed = 1.5 },
	sitter = { joint = "Right Shoulder", amp = 0.1, speed = 0.5 },
}

local function collectCast()
	for _, f in ipairs(workspace:GetChildren()) do
		if f.Name == "TownFolk" then
			for _, m in ipairs(f:GetChildren()) do
				-- NPC pass 1: stock R6 People models own their idle and walk through joint C0 on the
				-- server. This client loop must not touch their joints (and never Right Shoulder.Transform).
				local person = m:IsA("Model") and (m:GetAttribute("PersonId") ~= nil or m:GetAttribute("HG_TalkDressed") == true)
				if m:IsA("Model") and not person then
					local role = string.lower(m.Name)
					local cfg = nil
					for key, c in pairs(ROLE) do
						if string.find(role, key) then
							cfg = c
							break
						end
					end
					cfg = cfg or { joint = "Right Shoulder", amp = 0.2, speed = 1.0 }
					local joint = nil
					local work = nil
					for _, d in ipairs(m:GetDescendants()) do
						if d:IsA("Motor6D") then
							if d.Name == "WorkShoulder" then
								work = d
							elseif d.Name == cfg.joint then
								joint = d
							end
						end
					end
											if work then
							table.insert(cast, { model = m, joint = work, base = work.C0, cfg = cfg, phase = math.random() * 6 })
						elseif joint then
							table.insert(cast, { model = m, joint = joint, base = joint.C0, cfg = cfg, phase = math.random() * 6 })
						else
						-- no motor: turn the arm part itself, if it is anchored
						local arm = m:FindFirstChild("RightUpperArm") or m:FindFirstChild("LeftUpperArm")
						if arm and arm:IsA("BasePart") and arm.Anchored then
							table.insert(cast, { model = m, part = arm, base = arm.CFrame, cfg = cfg, phase = math.random() * 6 })
						end
					end
				end
			end
		end
	end
	local names = {}
	for _, c in ipairs(cast) do
		table.insert(names, c.model.Name)
	end
	print(string.format("[Motion] NPC work loops: %d (%s)", #cast, table.concat(names, ", ")))
	local cnames = {}
	for _, c in ipairs(creatures) do
		table.insert(cnames, c.part.Parent.Name)
	end
	print(string.format("[Motion] creature idle: %d (%s)", #creatures, table.concat(cnames, ", ")))
end

local function tickCast(t)
	for i = #cast, 1, -1 do
		local c = cast[i]
		local alive = (c.joint and c.joint.Parent) or (c.part and c.part.Parent)
		if not alive then
			table.remove(cast, i)
		else
			local s = math.sin(t * c.cfg.speed + c.phase)
			if c.joint and c.joint.Parent then
				-- R6 rule: joint C0 only, never a joint Transform write.
				c.joint.C0 = c.base * CFrame.Angles(s * c.cfg.amp, 0, 0)
			elseif c.part and c.part.Parent then
				c.part.CFrame = c.base * CFrame.Angles(s * c.cfg.amp, 0, 0)
			end
		end
	end
	for i = #creatures, 1, -1 do
		local c = creatures[i]
		if not (c.part and c.part.Parent) or not (c.model and c.model.Parent) then
			table.remove(creatures, i)
		else
			local pivot = c.model:GetPivot()
			c.part.CFrame = pivot * c.offset * CFrame.new(0, math.sin(t * 1.4 + c.phase) * 0.12, 0)
				* CFrame.Angles(0, math.sin(t * 0.6 + c.phase) * 0.12, 0)
		end
	end
end

task.spawn(function()
	task.wait(3)
	collect()
	collectCast()
	print(string.format("[Motion] animated parts: water %d, wind %d, fire %d, cast %d, total %d",
		used.water, used.wind, used.fire, used.cast, #moving))
	local order = {}
	for a, n in pairs(areaCounts) do
		table.insert(order, string.format("%s %d", a, n))
	end
	table.sort(order)
	print("[Motion] by area: " .. table.concat(order, ", "))
	local t0 = os.clock()
	RunService.Heartbeat:Connect(function()
		local now = os.clock()
		if now - t0 < TICK then
			return
		end
		t0 = now
		tick(now)
		tickCast(now)
	end)
end)
