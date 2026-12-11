--!nonstrict
-- StarterPlayerScripts/BetaClient/WorldMotionClient
-- Pass 65: the world moves, calmly and cheaply. Water drips, canopies and moss sway, banners and ropes
-- lean, flames flicker in size and light, and the cast breathes and turns its head. Everything runs on
-- one slow tick on the client, so nothing is sent over the network.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local Lighting = game:GetService("Lighting")

local player = Players.LocalPlayer

local TICK = 0.12 -- about eight updates a second
local moving = {} -- { part, base, kind, phase, amp }
local counts = {}

local function add(part, kind, amp)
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
	if (areaUsed[a] or 0) >= AREA_CAP then
		return false
	end
	areaUsed[a] = (areaUsed[a] or 0) + 1
	used[kind] += 1
	return true
end

local function collect()
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") then
			local n = string.lower(d.Name)
			if (string.find(n, "fall") or string.find(n, "cascade") or string.find(n, "water")) and want("water", d.Position) then
				add(d, "water", 0.6)
				note(d.Position)
			elseif (string.find(n, "crown plate") or string.find(n, "canopy layer") or string.find(n, "hanging moss")
				or string.find(n, "banner") or string.find(n, "rope")) and want("wind", d.Position) then
				add(d, "wind", 1)
				note(d.Position)
			elseif (string.find(n, "flame") or string.find(n, "brazier") or string.find(n, "cage lamp")) and want("fire", d.Position) then
				add(d, "fire", 1)
				note(d.Position)
			elseif (d:IsA("BasePart") and (d.Name == "Head" or d.Name == "Head ") and d.Parent and d.Parent:IsA("Model")
				and want("cast", d.Position)) then
				add(d, "cast", 1)
				note(d.Position)
			end
		end
	end
end

local function tick(t)
	for _, m in ipairs(moving) do
		local p = m.part
		if p.Parent then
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

task.spawn(function()
	task.wait(3)
	collect()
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
	end)
end)
