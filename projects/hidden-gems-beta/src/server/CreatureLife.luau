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

-- Pass 147: where a body may step. Pure numbers, so the choice of a slide is tested headless.
local SeamWalk = require(script.Parent:WaitForChild("SeamWalk"))

local CreatureLife = {}

local TICK = 0.1
-- Pass 141: a hard cap on the lantern moths. The number is counted at runtime and printed once; any moth
-- over the cap is hidden and given no behaviour. Pass 146: the cap counts the KIND, not the model name, so
-- the moths called `GlowMoth` in BETA and the ones called `HG_Creature_W02_02_moth` on a map both count.
local MOTH_KIND = "LanternMoth"
local MOTH_MAX = 6
-- One short call sound per creature, a built-in Roblox sound so no upload is needed. A real roar needs one.
local CALL_SOUND = "rbxasset://sounds/bass.wav"
local FLEE_SECONDS = 3
-- Pass 145: the owner's number. A creature runs when a player is inside 8 studs, not 12.
local FLEE_RANGE = 8
local CALL_EVERY = 11
-- A creature never stands on a seam: every ore seam carries `SeamTier`, and a target within this many studs
-- of one is refused, so a seam is never hidden by a body.
local SEAM_CLEAR = 4

-- What each kind does. Speed is studs per second, range is how far it strays from home, lift is how high it
-- keeps its body off the ground (the bats and moths fly).
--
-- Pass 146: the owner's four kinds are the rows. A kind is found by its `Kind` attribute first ('moth',
-- 'crab', 'skitter', 'grub'), then by the model name, so a place that calls the model `GlowMoth` and a place
-- that calls it `HG_Creature_W02_02_moth` run the same one loop.
local KINDS = {
	LanternMoth = { speed = 4, range = 8, lift = 2.5 },
	CaveCrab = { speed = 3, range = 7, lift = 0.7 },
	SandSkitter = { speed = 5, range = 9, lift = 0.0 },
	GeodeGrub = { speed = 2.5, range = 6, lift = 0.6 },
	-- The bat is not one of the owner's four. It keeps its own row, so it still walks its own loop.
	CaveBat = { speed = 7, range = 12, lift = 4.0 },
	Mundane_Lion = { speed = 6, range = 16, lift = 0.0 },
}

-- Every name a place may use for a kind. Lower case, spaces and underscores dropped, so 'Moth', 'moth' and
-- 'GlowMoth' all land on the lantern moth.
local ALIASES = {
	moth = "LanternMoth", lanternmoth = "LanternMoth", glowmoth = "LanternMoth",
	crab = "CaveCrab", cavecrab = "CaveCrab", crystalcrab = "CaveCrab",
	skitter = "SandSkitter", sandskitter = "SandSkitter",
	grub = "GeodeGrub", geodegrub = "GeodeGrub", beetle = "GeodeGrub", rockbeetle = "GeodeGrub",
	bat = "CaveBat", cavebat = "CaveBat",
	mundanelion = "Mundane_Lion",
}

local function slug(text): string
	return string.gsub(string.lower(tostring(text)), "[%s_%-]", "")
end

-- The row for a model, and the row's name. `nil` means this model is not a creature.
local function kindOf(model): (any, string?)
	if typeof(model) ~= "Instance" then
		return nil
	end
	local named = model:GetAttribute("Kind")
	if type(named) == "string" then
		local row = ALIASES[slug(named)]
		if row then
			return KINDS[row], row
		end
	end
	local name = slug(model.Name)
	if ALIASES[name] then
		local row = ALIASES[name]
		return KINDS[row], row
	end
	-- a place may prefix the kind ('HG_Creature_W02_02_moth'): the longest alias the name ends with wins
	local best, longest = nil, 0
	for alias, row in pairs(ALIASES) do
		if #alias > longest and string.sub(name, -#alias) == alias then
			best, longest = row, #alias
		end
	end
	if best then
		return KINDS[best], best
	end
	return nil
end

local herd = {}

-- Pass 143: a player's character model carries the player's own name, and the test player is called
-- Mundane_Lion, which is also a creature kind. `collect()` matched it by name, so `prepareRig` treated the
-- player's rig as a prop: EvaluateStateMachine false, WalkSpeed 0, JumpPower 0, the root anchored and the
-- Root joint disabled. That is why BETA's player joined anchored, in FallingDown, and could not walk.
-- A model that belongs to a player is never a creature, whatever its name.
-- Pass 3 round 6: a name equality also refused the real town lion model `Mundane_Lion` whenever the
-- owner/test account `Mundane_Lion` was in the server. Ownership is model identity only, never a name.
local function belongsToPlayer(model): boolean
	if typeof(model) ~= "Instance" then
		return false
	end
	if Players:GetPlayerFromCharacter(model) then
		return true
	end
	-- PASS 229: the engine's own ownership, not a name: a Humanoid with a Player set belongs to that player.
	local hum = model:FindFirstChildOfClass("Humanoid")
	if hum and hum.Player then
		return true
	end
	for _, player in ipairs(Players:GetPlayers()) do
		if player.Character == model then
			return true
		end
	end
	return false
end

-- A jointed rig cannot be moved by writing the model's pivot: the joints pull it back (measured on the lion:
-- 0.60 of a 3 stud move, and 0.02 studs in 2 s of Humanoid:MoveTo). So the rig gets one root part, pinned to
-- its lower torso by an explicit Motor6D in place of the animated `Root` joint, and only that part is moved.
local function prepareRig(model)
	if typeof(model) ~= "Instance" then
		return nil
	end
	local hum = model:FindFirstChildOfClass("Humanoid")
	local root = model:FindFirstChild("HumanoidRootPart")
	if not root then
		return nil
	end
	-- Pass 143: asked a second time here, because this is the one function that freezes a rig.
	if belongsToPlayer(model) then
		return nil
	end
	if hum then
		-- a prop, not a player: the state machine must not move the body out from under the walk
		hum.EvaluateStateMachine = false
		hum.WalkSpeed = 0
		hum.JumpPower = 0
	end
	local body = model:FindFirstChild("LowerTorso") or model:FindFirstChild("Torso") or model.PrimaryPart
	if not body then
		return root
	end
	if not root:FindFirstChild("RootDrive") then
		local c0, c1 = CFrame.new(), CFrame.new()
		local animated = model:FindFirstChild("Root", true)
		if animated and animated.ClassName == "AnimationConstraint" then
			local ac = animated :: any
			c0 = ac.Attachment0 and ac.Attachment0.CFrame or c0
			c1 = ac.Attachment1 and ac.Attachment1.CFrame or c1
			ac.Enabled = false
		end
		local motor = Instance.new("Motor6D")
		motor.Name = "RootDrive"
		motor.Part0 = root
		motor.Part1 = body
		motor.C0 = c0
		motor.C1 = c1
		motor.Parent = root
	end
	root.Anchored = true
	return root
end

-- One sound per creature, played only when it is not already playing, so a call cannot stack.
local function callSound(model, anchor)
	if typeof(model) ~= "Instance" then
		return nil
	end
	local holder = model:FindFirstChild("HGCall")
	local parent = nil
	if typeof(anchor) == "Instance" and anchor:IsA("BasePart") then
		parent = anchor
	elseif model.PrimaryPart and model.PrimaryPart:IsA("BasePart") then
		parent = model.PrimaryPart
	else
		for _, d in ipairs(model:GetDescendants()) do
			if d:IsA("BasePart") then
				parent = d
				break
			end
		end
	end
	if not parent then
		return nil
	end
	if holder and holder:IsA("Sound") then
		if holder.Parent ~= parent then
			holder.Parent = parent
		end
		holder.SoundId = CALL_SOUND
		holder.Looped = false
		holder.Volume = 0.45
		holder.RollOffMinDistance = 10
		holder.RollOffMaxDistance = 70
		return holder
	end
	if holder then
		holder.Name = "HGCall_legacy"
	end
	local sound = Instance.new("Sound")
	sound.Name = "HGCall"
	sound.SoundId = CALL_SOUND
	sound.Looped = false
	sound.Volume = 0.45
	sound.RollOffMinDistance = 10
	sound.RollOffMaxDistance = 70
	sound.Parent = parent
	return sound
end

local function nearestPlayer(position)
	if typeof(position) ~= "Vector3" then
		return nil, math.huge
	end
	local best, bestDistance = nil, math.huge
	for _, player in ipairs(Players:GetPlayers()) do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if root and root:IsA("BasePart") then
			local p = root.Position
			if p.X == p.X and p.Y == p.Y and p.Z == p.Z and math.abs(p.X) ~= math.huge and math.abs(p.Y) ~= math.huge and math.abs(p.Z) ~= math.huge then
				local distance = (p - position).Magnitude
				if distance < bestDistance then
					best, bestDistance = character, distance
				end
			end
		end
	end
	return best, bestDistance
end

-- A waypoint a short walk from home, at the same height, so a beetle stays on its ledge.
local function waypoint(home, range)
	if typeof(home) ~= "Vector3" or type(range) ~= "number" or range ~= range or math.abs(range) == math.huge
		or home.X ~= home.X or home.Y ~= home.Y or home.Z ~= home.Z
		or math.abs(home.X) == math.huge or math.abs(home.Y) == math.huge or math.abs(home.Z) == math.huge then
		return home
	end
	local angle = math.random() * math.pi * 2
	local radius = range * (0.35 + math.random() * 0.65)
	return home + Vector3.new(math.cos(angle) * radius, 0, math.sin(angle) * radius)
end

-- Pass 145: the seam list, read once at start and refreshed with the herd.
-- Pass 147: the same list in flat numbers, which is the form `SeamWalk` takes.
local seams = {}
local seamSpots = {}

local function collectSeams()
	seams = {}
	seamSpots = {}
	for _, thing in ipairs(workspace:GetDescendants()) do
		-- a seam is a MODEL with `SeamTier` (VillageCavern marks the outcrops), not a bare part
		if thing:GetAttribute("SeamTier") then
			if thing:IsA("BasePart") then
				table.insert(seams, thing.Position)
			elseif thing:IsA("Model") then
				table.insert(seams, thing:GetPivot().Position)
			end
		end
	end
	for _, spot in ipairs(seams) do
		table.insert(seamSpots, { x = spot.X, z = spot.Z })
	end
end

local function clearOfSeams(point): boolean
	if typeof(point) ~= "Vector3" or point.X ~= point.X or point.Y ~= point.Y or point.Z ~= point.Z
		or math.abs(point.X) == math.huge or math.abs(point.Y) == math.huge or math.abs(point.Z) == math.huge then
		return false
	end
	for _, seam in ipairs(seams) do
		if Vector2.new(seam.X - point.X, seam.Z - point.Z).Magnitude < SEAM_CLEAR then
			return false
		end
	end
	return true
end

-- A waypoint that stands clear of every seam, or home if eight tries all land near one.
local function safeWaypoint(home, range)
	if typeof(home) ~= "Vector3" or type(range) ~= "number" or range ~= range or math.abs(range) == math.huge or range < 0 then
		return home
	end
	for _ = 1, 8 do
		local point = waypoint(home, range)
		if clearOfSeams(point) then
			return point
		end
	end
	return home
end

-- A creature never leaves its own area: the target is clamped to `range` of home, measured flat.
local function inArea(home, point, range)
	if typeof(home) ~= "Vector3" or typeof(point) ~= "Vector3" or type(range) ~= "number" or range ~= range or math.abs(range) == math.huge or range < 0
		or home.X ~= home.X or home.Y ~= home.Y or home.Z ~= home.Z
		or point.X ~= point.X or point.Y ~= point.Y or point.Z ~= point.Z
		or math.abs(home.X) == math.huge or math.abs(home.Y) == math.huge or math.abs(home.Z) == math.huge
		or math.abs(point.X) == math.huge or math.abs(point.Y) == math.huge or math.abs(point.Z) == math.huge then
		return point
	end
	local flat = Vector2.new(point.X - home.X, point.Z - home.Z)
	if flat.Magnitude <= range then
		return point
	end
	local edge = home + Vector3.new(flat.Unit.X, 0, flat.Unit.Y) * range
	return Vector3.new(edge.X, point.Y, edge.Z)
end

local function collect()
	collectSeams()
	herd = {}
	for _, model in ipairs(workspace:GetDescendants()) do
		local kind, kindName = nil, nil
		if model:IsA("Model") then
			kind, kindName = kindOf(model)
		end
		if kind and belongsToPlayer(model) then
			kind, kindName = nil, nil
		end
		if kind then
			local pivot = model:GetPivot()
			local root = prepareRig(model)
			table.insert(herd, {
				model = model,
				kind = kind,
				kindName = kindName,
				root = root,
				sound = root and callSound(model, root) or nil,
				home = pivot.Position,
				facing = pivot.LookVector,
				target = pivot.Position,
				calls = 0,
				fled = 0,
				held = 0,
				walked = 0,
				nextCall = os.clock() + math.random() * CALL_EVERY,
				fleeUntil = 0,
			})
			model:SetAttribute("HG_Walk", 0)
			model:SetAttribute("HG_Calls", 0)
			model:SetAttribute("HG_Fled", 0)
			-- Pass 146: the kind this body runs, so a check from outside needs no name table.
			model:SetAttribute("HG_Kind", kindName)
			-- Pass 145: the home point is on record, so the area rule can be checked from outside.
			model:SetAttribute("HG_Home", pivot.Position)
		end
	end
	print(string.format("[CreatureLife] %d creatures awake, %d seams kept clear, flee at %d studs, 1 tick of %.2f s",
		#herd, #seams, FLEE_RANGE, TICK))
	-- the harness counts the lantern moths at runtime and prints the number once
	local moths = 0
	for _, entry in ipairs(herd) do
		if entry.kindName == MOTH_KIND then
			moths += 1
		end
	end
	local hidden = 0
	if moths > MOTH_MAX then
		local seen = 0
		for _, entry in ipairs(herd) do
			if entry.kindName == MOTH_KIND then
				seen += 1
				if seen > MOTH_MAX then
					for _, part in ipairs(entry.model:GetDescendants()) do
						if part:IsA("BasePart") then
							part.Transparency = 1
							part.CanCollide = false
							part.CanQuery = false
						end
					end
					entry.quiet = true
					hidden += 1
				end
			end
		end
	end
	print(string.format("[CreatureLife] lantern moths: %d of a hard max of %d (%d hidden)", moths, MOTH_MAX, hidden))
	for _, name in ipairs({ "LanternMoth", "CaveCrab", "SandSkitter", "GeodeGrub", "CaveBat", "Mundane_Lion" }) do
		local count = 0
		for _, entry in ipairs(herd) do
			if entry.kindName == name then
				count += 1
			end
		end
		print(string.format("[CreatureLife] %s: %d", name, count))
	end
end

local function step(entry, dt, now)
	if type(entry) ~= "table" or typeof(entry.model) ~= "Instance" then
		return
	end
	if type(entry.kind) ~= "table" then
		return
	end
	local model = entry.model
	if not model.Parent or entry.quiet then
		return
	end
	local kind = entry.kind
	local position = model:GetPivot().Position
	local player, distance = nearestPlayer(position)
	if distance < FLEE_RANGE and player then
		-- run: away from the player for a few seconds. Pass 141: when the player stands on the creature the
		-- away vector is zero, and the old code then set the target to home, which is where the creature was
		-- standing - so the lion never moved. A random direction breaks that tie.
		if now > entry.fleeUntil then
			entry.fled += 1
			model:SetAttribute("HG_Fled", entry.fled)
		end
		entry.fleeUntil = now + FLEE_SECONDS
		local away = position - player.HumanoidRootPart.Position
		local flatAway = Vector3.new(away.X, 0, away.Z)
		local direction = if flatAway.Magnitude > 0.5 then flatAway.Unit
			else Vector3.new(math.random() - 0.5, 0, math.random() - 0.5).Unit
		local runTo = inArea(entry.home, entry.home + direction * kind.range, kind.range)
		entry.target = if clearOfSeams(runTo) then runTo else safeWaypoint(entry.home, kind.range)
	elseif (entry.target - position).Magnitude < 1.5 then
		-- arrived, or the flee point is where it already stands: choose a walk of its own
		entry.target = safeWaypoint(entry.home, kind.range)
	end

	-- Pass 145: stay inside the area, whatever the target says.
	entry.target = inArea(entry.home, entry.target, kind.range)
	model:SetAttribute("HG_Area", Vector2.new(position.X - entry.home.X, position.Z - entry.home.Z).Magnitude)
	model:SetAttribute("HG_Range", kind.range)

	local goal = entry.target
	local flat = Vector3.new(goal.X, position.Y, goal.Z)
	local delta = flat - position
	local distanceToGoal = delta.Magnitude
	model:SetAttribute("HG_Goal", distanceToGoal)
	if distanceToGoal > 0.2 then
		local stepLength = math.min(kind.speed * dt, distanceToGoal)
		local want = delta.Unit * stepLength
		-- Pass 145: clamp the STEP as well as the target, so a body can never be outside its area even for a
		-- tick. Pass 147: the step is a CHOICE, not a stop. The wanted step first, then a slide along the seam
		-- either way, then a step away, then the clearest of eight directions, and only then hold. A body was
		-- measured 3.90 studs from a seam (0.10 inside the 4.00 rule) while holding was the only answer.
		local nx, nz, how, gap = SeamWalk.next(position.X, position.Z, want.X, want.Z,
			entry.home.X, entry.home.Z, kind.range, seamSpots, SEAM_CLEAR)
		local nextPosition = Vector3.new(nx, position.Y, nz)
		model:SetAttribute("HG_Clear", gap)
		model:SetAttribute("HG_Step", how)
		if how == "hold" then
			entry.held += 1
			model:SetAttribute("HG_Held", entry.held)
			entry.target = safeWaypoint(entry.home, kind.range)
		else
			entry.walked += (nextPosition - position).Magnitude
			local facing = Vector3.new(nx - position.X, 0, nz - position.Z)
			local ahead = if facing.Magnitude > 1e-3 then facing.Unit else delta.Unit
			local look = CFrame.lookAt(nextPosition + Vector3.new(0, kind.lift, 0), nextPosition + ahead * 4 + Vector3.new(0, kind.lift, 0))
			if entry.root and entry.root.Parent then
				entry.root.CFrame = look
			else
				model:PivotTo(look)
			end
			model:SetAttribute("HG_Walk", entry.walked)
		end
	end

	-- Pass 146: the area rule is kept on the body that results, not only on the point we asked for. A body
	-- found outside its range is set back on the edge and its waypoint is cleared, so a walk starts again
	-- from inside. This is what makes "never leave their own area" true whatever else moves a body.
	local settled = model:GetPivot()
	local drift = Vector2.new(settled.Position.X - entry.home.X, settled.Position.Z - entry.home.Z)
	if drift.Magnitude > kind.range + 0.05 then
		local edge = entry.home + Vector3.new(drift.Unit.X, 0, drift.Unit.Y) * kind.range
		local pulled = CFrame.new(edge.X, settled.Position.Y, edge.Z) * settled.Rotation
		if entry.root and entry.root.Parent then
			entry.root.CFrame = pulled
		else
			model:PivotTo(pulled)
		end
		entry.target = safeWaypoint(entry.home, kind.range)
		settled = model:GetPivot()
		-- Pass 146: the pull must not park a body on a seam. If the edge it was pulled to is inside the
		-- clearance, the body walks in toward its own home until it is clear (a grub was measured 2.01
		-- studs from a seam before this).
		if not clearOfSeams(settled.Position) then
			local spot = settled.Position
			for step = 1, 10 do
				local probe = spot + (entry.home - spot).Unit * (1.5 * step)
				if clearOfSeams(probe) then
					spot = probe
					break
				end
			end
			local pulledIn = CFrame.new(spot) * settled.Rotation
			if entry.root and entry.root.Parent then
				entry.root.CFrame = pulledIn
			else
				model:PivotTo(pulledIn)
			end
			settled = model:GetPivot()
		end
		drift = Vector2.new(settled.Position.X - entry.home.X, settled.Position.Z - entry.home.Z)
	end

	-- Pass 147: the last word. Whatever moved the body - the walk, the pull back into the area, a call hop -
	-- the body does not end closer than SEAM_CLEAR to a seam. A body was measured 2.99 studs from a seam
	-- after a teleport put it outside its area and the pull brought it back across the seam.
	local nowClear = SeamWalk.clearance(settled.Position.X, settled.Position.Z, seamSpots)
	if nowClear + 1e-6 < SEAM_CLEAR then
		local nx, nz, gap = SeamWalk.pullOut(settled.Position.X, settled.Position.Z,
			entry.home.X, entry.home.Z, kind.range, seamSpots, SEAM_CLEAR)
		local fixed = CFrame.new(nx, settled.Position.Y, nz) * settled.Rotation
		if entry.root and entry.root.Parent then
			entry.root.CFrame = fixed
		else
			model:PivotTo(fixed)
		end
		settled = model:GetPivot()
		nowClear = gap
	end
	model:SetAttribute("HG_Clear", nowClear)
	drift = Vector2.new(settled.Position.X - entry.home.X, settled.Position.Z - entry.home.Z)
	model:SetAttribute("HG_Area", drift.Magnitude)

	-- a call: face the nearest player and hop once
	if player and now >= entry.nextCall and distance > 4 then
		entry.nextCall = now + CALL_EVERY + math.random() * 5
		entry.calls += 1
		model:SetAttribute("HG_Calls", entry.calls)
		if entry.sound and not entry.sound.IsPlaying then
			entry.sound:Play()
		end
		local here = model:GetPivot().Position
		local toward = (player.HumanoidRootPart.Position - here)
		if toward.Magnitude > 0.1 then
			local hop = CFrame.lookAt(here + Vector3.new(0, kind.lift + 0.35, 0), here + toward.Unit * 4)
			local drop = CFrame.lookAt(here + Vector3.new(0, kind.lift, 0), here + toward.Unit * 4)
			if entry.root and entry.root.Parent then
				entry.root.CFrame = hop
			else
				model:PivotTo(hop)
			end
			task.delay(0.25, function()
				if model.Parent then
					if entry.root and entry.root.Parent then
						entry.root.CFrame = drop
					else
						model:PivotTo(drop)
					end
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
							local _player, distance = nearestPlayer(cap.part.Position)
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

-- Pass 146: the kind table and the name lookup are readable from outside, so a check in Play can ask
-- "what would this model run as?" without a second copy of the rules.
CreatureLife.KINDS = KINDS
CreatureLife.ALIASES = ALIASES
CreatureLife.kindOf = kindOf

return CreatureLife
