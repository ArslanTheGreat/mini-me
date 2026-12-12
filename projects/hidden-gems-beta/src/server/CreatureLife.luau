--!nonstrict
-- ServerScriptService/BetaServer/CreatureLife
-- Pass 140, first increment of the creature behaviour job. The four kinds are placed and only breathe:
-- `CreatureIdle` sways them on the client. This module gives them a place to walk, a reason to run and a
-- call, and gives the lantern fungus a cap that shuts.
--
-- The parts are anchored, so the whole model is moved with `Model:PivotTo` once per tick; the client's idle
-- sway is written relative to the model pivot, so a walk is not undone by it.
--
-- No sound asset is used: a call is a head turn toward the nearest player and a small hop, with the count on
-- `HG_Calls`. A real call sound needs an uploaded id, and that is written down in `plans/creature-behaviour.md`.

local RunService = game:GetService("RunService")
local Players = game:GetService("Players")

local CreatureLife = {}

local TICK = 0.1
local FLEE_SECONDS = 3
local FLEE_RANGE = 12
local CALL_EVERY = 11

-- What each kind does. Speed is studs per second, range is how far it strays from home, lift is how high it
-- keeps its body off the ground (the bats and moths fly).
local KINDS = {
	CaveBat = { speed = 7, range = 12, lift = 4.0 },
	GlowMoth = { speed = 4, range = 8, lift = 2.5 },
	RockBeetle = { speed = 2.5, range = 6, lift = 0.6 },
	Mundane_Lion = { speed = 6, range = 16, lift = 0.0 },
}

local herd = {}

local function nearestPlayer(position)
	local best, bestDistance = nil, math.huge
	for _, player in ipairs(Players:GetPlayers()) do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if root then
			local distance = (root.Position - position).Magnitude
			if distance < bestDistance then
				best, bestDistance = character, distance
			end
		end
	end
	return best, bestDistance
end

-- A waypoint a short walk from home, at the same height, so a beetle stays on its ledge.
local function waypoint(home, range)
	local angle = math.random() * math.pi * 2
	local radius = range * (0.35 + math.random() * 0.65)
	return home + Vector3.new(math.cos(angle) * radius, 0, math.sin(angle) * radius)
end

local function collect()
	herd = {}
	for _, model in ipairs(workspace:GetDescendants()) do
		local kind = model:IsA("Model") and KINDS[model.Name]
		if kind then
			local pivot = model:GetPivot()
			table.insert(herd, {
				model = model,
				kind = kind,
				home = pivot.Position,
				facing = pivot.LookVector,
				target = pivot.Position,
				calls = 0,
				fled = 0,
				walked = 0,
				nextCall = os.clock() + math.random() * CALL_EVERY,
				fleeUntil = 0,
			})
			model:SetAttribute("HG_Walk", 0)
			model:SetAttribute("HG_Calls", 0)
			model:SetAttribute("HG_Fled", 0)
		end
	end
	print(string.format("[CreatureLife] %d creatures awake", #herd))
	for _, name in ipairs({ "CaveBat", "GlowMoth", "RockBeetle", "Mundane_Lion" }) do
		local count = 0
		for _, entry in ipairs(herd) do
			if entry.model.Name == name then
				count += 1
			end
		end
		print(string.format("[CreatureLife] %s: %d", name, count))
	end
end

local function step(entry, dt, now)
	local model = entry.model
	if not model.Parent then
		return
	end
	local kind = entry.kind
	local position = model:GetPivot().Position
	local player, distance = nearestPlayer(position)
	if distance < FLEE_RANGE and now > entry.fleeUntil - FLEE_SECONDS + 0.5 then
		-- run: away from the player, for a few seconds, and towards home if home is the far side
		if player then
			if now > entry.fleeUntil then
				entry.fled += 1
				model:SetAttribute("HG_Fled", entry.fled)
			end
			entry.fleeUntil = now + FLEE_SECONDS
			local away = (position - player.HumanoidRootPart.Position)
			entry.target = entry.home + (away.Magnitude > 0.1 and away.Unit or Vector3.zero) * kind.range
		end
	elseif now < entry.fleeUntil then
		-- keep running to the flee point, then go home
	elseif (entry.target - position).Magnitude < 1.2 then
		entry.target = waypoint(entry.home, kind.range)
	end

	local goal = entry.target
	local flat = Vector3.new(goal.X, position.Y, goal.Z)
	local delta = flat - position
	local distanceToGoal = delta.Magnitude
	if distanceToGoal > 0.2 then
		local stepLength = math.min(kind.speed * dt, distanceToGoal)
		local nextPosition = position + delta.Unit * stepLength
		entry.walked += stepLength
		local look = CFrame.lookAt(nextPosition + Vector3.new(0, kind.lift, 0), nextPosition + delta.Unit * 4 + Vector3.new(0, kind.lift, 0))
		model:PivotTo(look)
		if entry.walked - (model:GetAttribute("HG_Walk") or 0) >= 0.25 then
			model:SetAttribute("HG_Walk", entry.walked)
		end
	end

	-- a call: face the nearest player and hop once
	if player and now >= entry.nextCall and now > entry.fleeUntil then
		entry.nextCall = now + CALL_EVERY + math.random() * 5
		entry.calls += 1
		model:SetAttribute("HG_Calls", entry.calls)
		local here = model:GetPivot().Position
		local toward = (player.HumanoidRootPart.Position - here)
		if toward.Magnitude > 0.1 then
			model:PivotTo(CFrame.lookAt(here + Vector3.new(0, kind.lift + 0.35, 0), here + toward.Unit * 4))
			task.delay(0.25, function()
				if model.Parent then
					model:PivotTo(CFrame.lookAt(here + Vector3.new(0, kind.lift, 0), here + toward.Unit * 4))
				end
			end)
		end
	end
end

-- The lantern fungus: the cap shuts when a player comes close, and opens again when they walk away.
local caps = {}

local function collectCaps()
	caps = {}
	for _, model in ipairs(workspace:GetDescendants()) do
		if model:IsA("Model") and (model.Name:find("Fungus") or model.Name:find("LanternCap")) then
			local cap = model:FindFirstChild("Cap", true)
			if cap and cap:IsA("BasePart") then
				table.insert(caps, { part = cap, base = cap.CFrame, shut = false })
			end
		end
	end
	if #caps > 0 then
		print(string.format("[CreatureLife] %d lantern caps to shut", #caps))
	end
end

local function capsStep(now)
	for _, cap in ipairs(caps) do
		if cap.part.Parent then
			local player, distance = nearestPlayer(cap.part.Position)
			local shut = distance < 9
			if shut ~= cap.shut then
				cap.shut = shut
				cap.part.CFrame = if shut then cap.base * CFrame.Angles(math.rad(75), 0, 0) else cap.base
			end
		end
	end
end

function CreatureLife.start()
	collect()
	collectCaps()
	local accumulator = 0
	RunService.Heartbeat:Connect(function(dt)
		accumulator += dt
		if accumulator < TICK then
			return
		end
		local now = os.clock()
		accumulator = 0
		for _, entry in ipairs(herd) do
			step(entry, TICK, now)
		end
		capsStep(now)
	end)
	task.delay(20, function()
		collect()
		collectCaps()
	end)
	print("[CreatureLife] walking, calling, fleeing")
end

return CreatureLife
