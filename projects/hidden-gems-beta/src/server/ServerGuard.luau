--!nonstrict
-- ServerScriptService/BetaServer/ServerGuard
-- Pass 115. A real player in a friend's Studio died about a second after every spawn. The place already knew this
-- fault: TestHarness (pass 103) recorded that a character rig with no Motor6D joints has no neck, and a Humanoid
-- with RequiresNeck still on kills itself about a second after it appears. That fix was Studio only, so a player
-- whose rig differs from the owner's lost the race and died over and over.
--
-- This module does the same repair on EVERY server, for EVERY player, and it also handles the two other ways a
-- spawn can kill:
--   1. a character that comes up dead, or dies within a few seconds of spawning, gets a fresh character instead of
--      a death loop (counted, with one log line each time);
--   2. a character that lands below the dead line is moved to the village spawn ground, not left to fall;
--   3. every SpawnLocation that is not the village spawn, or that sits under the map, is turned off before a
--      player can use it (hidden, never deleted).
-- Nothing here writes a character's position while it is standing on ground, so a player is never moved.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local Guard = {}
local started = false

local VILLAGE_SPAWN = Vector3.new(4000, 3.5, 812)
local SPAWN_RADIUS = 60      -- Pass 49: the village spawn must sit near the village, not under the map
local DEAD_LINE = -60          -- a character below this is out of the world
local GRACE = 6                -- seconds after spawn in which a death is treated as a spawn fault
local SPAM = 3                 -- deaths closer together than this count as a loop
local MAX_FIXES = 3            -- fresh characters per player before we stop and log loudly

local deaths = {}              -- [player] = { n = number, at = os.clock }
local fixes = {}               -- [player] = number of fresh characters granted

local function log(line)
	print("[Guard] " .. line)
end

local function villageSpawn(): BasePart?
	for _, names in ipairs({
		{ "HG_Town_G0", "HG_Town_G9_Props" },
		{ "HG_Wellmouth_G0", "HG_Wellmouth_G9_Props" },
	}) do
		local town = workspace:FindFirstChild(names[1])
		local props = town and town:FindFirstChild(names[2])
		local spawn = props and props:FindFirstChild("HG_Spawn")
		-- Pass 49: accept only a live SpawnLocation near the village. A stray BasePart or under-map spawn
		-- named HG_Spawn was used as the village spawn and could drop a player into the void.
		if spawn and spawn:IsA("SpawnLocation") and spawn.Position.Y >= DEAD_LINE
			and (spawn.Position - VILLAGE_SPAWN).Magnitude <= SPAWN_RADIUS then
			return spawn
		end
	end
	-- A map place has no BETA town props: its own SpawnLocation at the arrival is the one good spawn
	-- (Hollow Lanterns and Lost Meridian both carry HG_Beta_PlaceInfo.MapKey).
	-- HG_Beta_PlaceInfo is live-only: placed by hand in ReplicatedStorage of Hollow Lanterns and Lost
	-- Meridian (docs/W02-W03-INVENTORY.md), not built by default.project.json. It is nil in BETA, so
	-- the lookup stays optional and MapKey is checked as a StringValue before its value is read.
	local info = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Beta_PlaceInfo")
	local mapKey = info and info:FindFirstChild("MapKey")
	if mapKey and mapKey:IsA("StringValue") and mapKey.Value ~= "BETA" then
		local own = workspace:FindFirstChild("SpawnLocation")
		if own and own:IsA("SpawnLocation") and own.Position.Y >= DEAD_LINE then
			return own
		end
	end
	return nil
end

-- Pass 49: measure a floor with an overlap column, not a ray. Floors with CanQuery=false are solid under
-- a body but a ray passes straight through them. Returns the highest collidable top near fromY.
local function measureFloor(x, z, fromY)
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.RespectCanCollide = true
	local plate = workspace:FindFirstChild("HG_SpawnFloor")
	params.FilterDescendantsInstances = if plate then { plate } else {}
	local parts = workspace:GetPartBoundsInBox(CFrame.new(x, fromY - 8, z), Vector3.new(2.5, 16, 2.5), params)
	local top = nil
	for _, part in ipairs(parts) do
		if part:IsA("BasePart") and part.CanCollide then
			local up = part.CFrame.UpVector
			local reach = math.abs(up.Y) * part.Size.Y / 2 + math.abs(part.CFrame.RightVector.Y) * part.Size.X / 2 + math.abs(part.CFrame.LookVector.Y) * part.Size.Z / 2
			local at = part.Position.Y + reach
			if at <= fromY + 2 and at >= fromY - 16 and (not top or at > top) then
				top = at
			end
		end
	end
	return top
end

-- Turn off every spawn that can drop a player into the void. Hidden, not deleted: the part stays in the place.
function Guard.fixSpawns()
	local good = villageSpawn()
	local off = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("SpawnLocation") and d.Enabled then
			local under = d.Position.Y < DEAD_LINE
			local ref = if good then good.Position else VILLAGE_SPAWN
			local farAway = (d.Position - ref).Magnitude > 400
			if under or farAway or (good and d ~= good) then
				d.Enabled = false
				d.Neutral = false
				off += 1
				log(string.format("spawn off: %s at %.0f,%.0f,%.0f (%s)",
					d:GetFullName(), d.Position.X, d.Position.Y, d.Position.Z,
					if under then "under the map" elseif farAway then "far from the village" else "not the village spawn"))
			end
		end
	end
	-- Pass 49: build or move the invisible floor plate; refresh the size too so a resized spawn pad still
	-- has ground across its full footprint. Kept inside fixSpawns so the Studio gate pin reads it there.
	local function placeSpawnFloor(x, floorY, z, sizeX, sizeZ)
		local plate = workspace:FindFirstChild("HG_SpawnFloor")
		if not plate then
			plate = Instance.new("Part")
			plate.Name = "HG_SpawnFloor"
			plate.Anchored = true
			plate.CanCollide = true
			plate.CanQuery = true
			plate.CanTouch = false
			plate.Transparency = 1
			plate.Parent = workspace
		end
		plate.Size = Vector3.new(math.max(12, sizeX), 1, math.max(12, sizeZ))
		plate.CFrame = CFrame.new(x, floorY - 0.5, z)
		return plate
	end
	if good then
		good.Enabled = true
		good.Neutral = true
		-- PASS 267: THE SPAWN PUT THE FEET IN THE AIR. A body on this pad read `footL 2.00 footR 2.00`
		-- above the street: the pad's top sat two studs above the ground under it, so every spawn began
		-- floating, fell, and `FallSave` or a fresh character caught it. The pad is dropped until its top
		-- surface is the floor a ray finds under it, so the feet start on the ground, not above it.
		-- PASS 268: ONE SOLID FLOOR UNDER THE SPAWN. The spawn pad itself is a SpawnLocation with
		-- CanCollide off. An invisible platform named `HG_SpawnFloor` is put with its TOP at the measured
		-- floor. Pass 49: measure with an overlap column so CanQuery=false floors are seen, keep the
		-- authored spawn yaw, and refresh the plate size on every call.
		local oldCF = good.CFrame
		local topWas = oldCF.Position.Y + good.Size.Y * 0.5
		local floorY = measureFloor(oldCF.Position.X, oldCF.Position.Z, topWas)
		if not floorY then
			local params = RaycastParams.new()
			params.FilterType = Enum.RaycastFilterType.Exclude
			params.FilterDescendantsInstances = { good }
			params.RespectCanCollide = true
			params.IgnoreWater = true
			local hit = workspace:Raycast(oldCF.Position + Vector3.new(0, 12, 0), Vector3.new(0, -60, 0), params)
			if hit then
				floorY = hit.Position.Y
			end
		end
		if floorY then
			-- the top of the pad is `position.Y + size.Y / 2`, so the position goes half a height BELOW the
			-- floor to make the top surface flush with it; keep the pad's turn for the player's facing.
			good.CFrame = CFrame.new(Vector3.new(good.Position.X, floorY - good.Size.Y * 0.5, good.Position.Z)) * (oldCF - oldCF.Position)
			log(string.format("spawn levelled: top was %.2f, floor is %.2f, top is now %.2f (%s)",
				topWas, floorY, good.Position.Y + good.Size.Y * 0.5, "overlap floor"))
		else
			floorY = 2
			log("spawn levelling skipped: no floor found under the village spawn")
		end
		local plate = placeSpawnFloor(oldCF.Position.X, floorY, oldCF.Position.Z, good.Size.X, good.Size.Z)
		-- PASS 279: A FLAT TEST PAD AND ITS LOW SLAB. A crouch or crawl shot must never be taken mid-fall again,
		-- so there is one invisible 12 x 1 x 12 pad with a known top, and an 8 stud slab whose bottom is 3.2
		-- studs above that top for the ceiling test.
		local TEST_TOP = 3.0
		local TEST_AT = Vector3.new(3990, TEST_TOP, 806)
		-- Map audit pass 2 round 1: the crouch, ceiling and parkour test blocks are Studio-only.
		-- On a live server they were visible collidable parts 12 studs from the village spawn.
		if RunService:IsStudio() then
		local pad = workspace:FindFirstChild("HG_TestPad")
		if not pad then
			pad = Instance.new("Part")
			pad.Name = "HG_TestPad"
			pad.Size = Vector3.new(12, 1, 12)
			pad.Anchored = true
			pad.CanCollide = true
			pad.Transparency = 1
			pad.Parent = workspace
		end
		pad.CFrame = CFrame.new(TEST_AT.X, TEST_TOP - 0.5, TEST_AT.Z)
		local slab = workspace:FindFirstChild("HG_TestSlab")
		if not slab then
			slab = Instance.new("Part")
			slab.Name = "HG_TestSlab"
			slab.Size = Vector3.new(8, 0.5, 8)
			slab.Anchored = true
			slab.CanCollide = true
			slab.Transparency = 0.35
			slab.Parent = workspace
		end
		-- bottom of the slab 3.2 above the pad top: centre is 0.25 higher than that bottom
		-- over the far edge of the pad, not the middle, so a body on the pad centre can stand and a body under
		-- the slab cannot
		slab.CFrame = CFrame.new(TEST_AT.X, TEST_TOP + 3.2 + 0.25, TEST_AT.Z + 4)
		-- PASS 280: PARKOUR GEOMETRY beside the pad, all measured from the pad top 3.00: a ledge 2 above,
		-- a bar 1.5 above for the vault, and a 6 stud wall for the mantle.
		local function block(name, size, at, colour)
			local part = workspace:FindFirstChild(name)
			if not part then
				part = Instance.new("Part")
				part.Name = name
				part.Size = size
				part.Anchored = true
				part.CanCollide = true
				part.Parent = workspace
			end
			part.Color = colour
			part.CFrame = CFrame.new(at)
			return part
		end
		block("HG_TestLedge", Vector3.new(4, 0.5, 4), Vector3.new(TEST_AT.X + 9, TEST_TOP + 2 - 0.25, TEST_AT.Z - 5), Color3.fromRGB(120, 90, 60))
		block("HG_TestBar", Vector3.new(4, 0.5, 3), Vector3.new(TEST_AT.X + 7, TEST_TOP + 3.0 - 0.25, TEST_AT.Z + 6), Color3.fromRGB(120, 90, 60))
		block("HG_TestWall", Vector3.new(4, 6, 3), Vector3.new(TEST_AT.X + 9, TEST_TOP + 3, TEST_AT.Z), Color3.fromRGB(150, 130, 100))
		log(string.format("test pad: HG_TestPad top %.2f at %.0f,%.0f; HG_TestSlab bottom %.2f",
			pad.Position.Y + 0.5, TEST_AT.X, TEST_AT.Z, slab.Position.Y - 0.25))
		end

		-- PASS 282: HG_MOVE_RIG, the coloured measuring rig. An R6 body in ServerStorage with every part its
		-- own colour and its own name, no clothes, no hair, nothing anchored. Our measuring pictures come from
		-- this rig from now on, never from the player. Set `ReplicatedStorage.HG_RigCommand` to "clone" and a
		-- copy stands on the pad as `workspace.HG_MoveRig`.
		local ServerStorage = game:GetService("ServerStorage")
		local RigColours = {
			Head = Color3.fromRGB(240, 214, 96),
			Torso = Color3.fromRGB(214, 74, 74),
			["Left Arm"] = Color3.fromRGB(96, 176, 96),
			["Right Arm"] = Color3.fromRGB(80, 148, 214),
			["Left Leg"] = Color3.fromRGB(150, 104, 200),
			["Right Leg"] = Color3.fromRGB(232, 148, 72),
			HumanoidRootPart = Color3.fromRGB(150, 150, 160),
		}
		local function buildMoveRig()
			local old = ServerStorage:FindFirstChild("HG_MoveRig")
			if old then
				old:Destroy()
			end
			local model = Instance.new("Model")
			model.Name = "HG_MoveRig"
			local function part(name, size, at)
				local p = Instance.new("Part")
				p.Name = name
				p.Size = size
				p.Color = RigColours[name] or Color3.new(1, 1, 1)
				p.Material = Enum.Material.SmoothPlastic
				p.Anchored = false
				p.CanCollide = false
				p.TopSurface = Enum.SurfaceType.Smooth
				p.BottomSurface = Enum.SurfaceType.Smooth
				p.CFrame = at
				p.Parent = model
				return p
			end
			local root = part("HumanoidRootPart", Vector3.new(2, 2, 1), CFrame.new(0, 0, 0))
			root.Transparency = 1
			local torso = part("Torso", Vector3.new(2, 2, 1), CFrame.new(0, 0, 0))
			local head = part("Head", Vector3.new(2, 1, 1), CFrame.new(0, 1.5, 0))
			local armL = part("Left Arm", Vector3.new(1, 2, 1), CFrame.new(-1.5, 0, 0))
			local armR = part("Right Arm", Vector3.new(1, 2, 1), CFrame.new(1.5, 0, 0))
			local legL = part("Left Leg", Vector3.new(1, 2, 1), CFrame.new(-0.5, -2, 0))
			local legR = part("Right Leg", Vector3.new(1, 2, 1), CFrame.new(0.5, -2, 0))
			-- PASS 286: THE FEET MUST HIT THE GROUND. Every part was CanCollide false, so the rig fell through the pad
			-- and every measurement was taken in the air. The two legs collide; nothing else does.
			legL.CanCollide = true
			legR.CanCollide = true
			local function joint(name, a, b, c0, c1)
				local m = Instance.new("Motor6D")
				m.Name = name
				m.Part0 = a
				m.Part1 = b
				m.C0 = c0
				m.C1 = c1 or CFrame.new()
				m.Parent = a
				return m
			end
			joint("Root", root, torso, CFrame.new(0, 0, 0))
			joint("Neck", torso, head, CFrame.new(0, 1, 0), CFrame.new(0, -0.5, 0))
			joint("Left Shoulder", torso, armL, CFrame.new(-1, 0.5, 0), CFrame.new(0, 0.5, 0))
			joint("Right Shoulder", torso, armR, CFrame.new(1, 0.5, 0), CFrame.new(0, 0.5, 0))
			joint("Left Hip", torso, legL, CFrame.new(-0.5, -1, 0), CFrame.new(0, 0.5, 0))
			joint("Right Hip", torso, legR, CFrame.new(0.5, -1, 0), CFrame.new(0, 0.5, 0))
			local humanoid = Instance.new("Humanoid")
			humanoid.RigType = Enum.HumanoidRigType.R6
			humanoid.HipHeight = 2
			humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
			humanoid.Parent = model
			model.PrimaryPart = root
			model.Parent = ServerStorage
			return model
		end
					local _rig = buildMoveRig()
		local rs = game:GetService("ReplicatedStorage")
		local cmd = rs:FindFirstChild("HG_RigCommand")
		if not cmd then
			cmd = Instance.new("StringValue")
			cmd.Name = "HG_RigCommand"
			cmd.Value = ""
			cmd.Parent = rs
		end
		task.spawn(function()
			local seen = cmd.Value
			while true do
				task.wait(0.25)
				if cmd.Value == "clone" and seen ~= "clone" then
					seen = "clone"
					local src = ServerStorage:FindFirstChild("HG_MoveRig")
					if src then
						local live = workspace:FindFirstChild("HG_MoveRig")
						if live then
							live:Destroy()
						end
						local copy = src:Clone()
						copy:PivotTo(CFrame.new(TEST_AT.X, TEST_TOP + 3, TEST_AT.Z))
						copy.Parent = workspace
						log(string.format("HG_MoveRig on the pad at %.0f,%.0f,%.0f with %d parts, no clothes",
							TEST_AT.X, TEST_TOP + 3, TEST_AT.Z, #copy:GetChildren()))
					end
				elseif cmd.Value ~= "clone" then
					seen = cmd.Value
				end
			end
		end)
		log(string.format("spawn floor: HG_SpawnFloor top at %.2f, spawn top at %.2f",
			plate.Position.Y + 0.5, good.Position.Y + good.Size.Y * 0.5))
		log(string.format("the village spawn is the only one on: %s at %.1f,%.1f,%.1f",
			good:GetFullName(), good.Position.X, good.Position.Y, good.Position.Z))
	else
		-- Pass 49: with no good village spawn, still build the measured village floor so a join or return
		-- never lands at 0,0,0 or floats.
		local fallbackY = measureFloor(VILLAGE_SPAWN.X, VILLAGE_SPAWN.Z, VILLAGE_SPAWN.Y + 2) or (VILLAGE_SPAWN.Y - 1.5)
		placeSpawnFloor(VILLAGE_SPAWN.X, fallbackY, VILLAGE_SPAWN.Z, 12, 12)
		log(string.format("WARNING: no village spawn found, fallback floor at %.1f,%.1f,%.1f", VILLAGE_SPAWN.X, fallbackY, VILLAGE_SPAWN.Z))
	end
	return off
end

-- Pass 49: keep the spawn clear of NPCs, props and low roofs. The overlap box covers body width and
-- head height above the feet, so a full town or an event NPC near the spawn cannot hold the player.
local function spotIsClear(cf: CFrame, char): boolean
	local overlap = OverlapParams.new()
	overlap.FilterType = Enum.RaycastFilterType.Exclude
	overlap.RespectCanCollide = true
	overlap.FilterDescendantsInstances = { char }
	local parts = workspace:GetPartBoundsInBox(cf * CFrame.new(0, 0.8, 0), Vector3.new(3.2, 5.6, 3.2), overlap)
	return #parts == 0
end

local function clearSpawnSpot(char, cf: CFrame): CFrame
	if spotIsClear(cf, char) then
		return cf
	end
	local rot = cf - cf.Position
	for _, off in ipairs({
		Vector3.new(0, 0, 2), Vector3.new(0, 0, -2), Vector3.new(2, 0, 0), Vector3.new(-2, 0, 0),
		Vector3.new(0, 0, 4), Vector3.new(0, 0, -4), Vector3.new(4, 0, 0), Vector3.new(-4, 0, 0),
	}) do
		local test = CFrame.new(cf.Position + off) * rot
		if spotIsClear(test, char) then
			return test
		end
	end
	return cf
end

local function facingFor(spot, target: Vector3): CFrame
	if spot then
		local rot = spot.CFrame - spot.CFrame.Position
		return CFrame.new(target) * rot
	end
	return CFrame.new(target)
end

local function hasGround(root: BasePart, char): boolean
	local overlap = OverlapParams.new()
	overlap.FilterType = Enum.RaycastFilterType.Exclude
	overlap.RespectCanCollide = true
	overlap.FilterDescendantsInstances = { char }
	local parts = workspace:GetPartBoundsInBox(CFrame.new(root.Position.X, root.Position.Y - 3, root.Position.Z), Vector3.new(2.5, 4, 2.5), overlap)
	return #parts > 0
end

-- Pass 49: a join in the middle of a save load can spawn at 0,0,0 or floating before data arrives.
local function needsSpawnFix(char, player): boolean
	local root = char:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return false
	end
	local p = root.Position
	if p.X ~= p.X or p.Y ~= p.Y or p.Z ~= p.Z then
		return true
	end
	if p.Magnitude < 1 then
		return true
	end
	if p.Y < DEAD_LINE then
		return true
	end
	local state = player and player:GetAttribute("HG_SaveState")
	if (state == nil or state == "loading") and not hasGround(root, char) then
		return true
	end
	return not hasGround(root, char)
end

local function moveToVillage(char)
	local root = char:FindFirstChild("HumanoidRootPart")
	if not root then
		return false
	end
	local spot = villageSpawn()
	-- Pass 46: a SpawnLocation sits with its centre half a height below its top, so adding 4 to its
	-- position left the root above the floor and dropped the body. Stand on the measured floor plate
	-- (or the top of the spawn pad), with the root 3 studs above the feet.
	local plate = workspace:FindFirstChild("HG_SpawnFloor")
	local top = nil
	if plate and plate:IsA("BasePart") then
		top = plate.Position.Y + plate.Size.Y / 2
	elseif spot then
		top = spot.Position.Y + spot.Size.Y / 2
	end
	local sx = if spot then spot.Position.X else VILLAGE_SPAWN.X
	local sz = if spot then spot.Position.Z else VILLAGE_SPAWN.Z
	local target = if top then Vector3.new(sx, top + 3.0, sz) else Vector3.new(VILLAGE_SPAWN.X, VILLAGE_SPAWN.Y, VILLAGE_SPAWN.Z)
	root.AssemblyLinearVelocity = Vector3.zero
	root.AssemblyAngularVelocity = Vector3.zero
	local chosen = clearSpawnSpot(char, facingFor(spot, target))
	root.CFrame = chosen
	log(string.format("%s fell to y %.0f, put back on the village ground at %.0f,%.0f,%.0f",
		char.Name, root.Position.Y, chosen.Position.X, chosen.Position.Y, chosen.Position.Z))
	return true
end

local function fixRig(char)
	local h = char:FindFirstChildOfClass("Humanoid")
	if not h then
		return nil
	end
	-- the pass-103 fault: no neck, so the Humanoid kills itself about a second after it appears
	local hadNeck = h.RequiresNeck
	h.RequiresNeck = false
	if h.MaxHealth < 100 then
		h.MaxHealth = 100
	end
	if h.Health <= 0 then
		h.Health = h.MaxHealth
	end
	if hadNeck then
		log(string.format("%s: RequiresNeck off, hp %.0f of %.0f", char.Name, h.Health, h.MaxHealth))
	end
	-- PASS 269: THE BODY HAD NO COLLIDER IN ITS LEGS. Measured on a live spawn: `Left Leg` CanCollide false,
	-- `Right Leg` false, `HumanoidRootPart` false, and only `Torso` and `Head` collided. The collision group is
	-- `p`, and `p` against `Default` is collidable, so the group was never the fault. With no collider in the
	-- legs the body sank until its torso caught, then dropped into the deep well: root y 5.03 at 0 s, 1.19 at
	-- 3 s, -24.56 at 5 s. A standing R6 body stands on its legs, so those two collide again on every spawn.
	local fixed = 0
	for _, name in ipairs({ "Left Leg", "Right Leg" }) do
		local leg = char:FindFirstChild(name)
		if leg and leg:IsA("BasePart") then
			leg.CanCollide = true
			leg.CanQuery = true
			fixed += 1
		end
	end
	if fixed > 0 then
		log(string.format("%s: %d leg(s) collide again", char.Name, fixed))
	end
	-- Humanoid:ApplyDescription dresses the rig asynchronously and can reset the limb colliders after the first
	-- repair. Watch the two legs for the first ten seconds and put the colliders back if they get cleared.
	task.spawn(function()
		local again = 0
		for _ = 1, 100 do
			task.wait(0.1)
			if not char.Parent then
				break
			end
			for _, name in ipairs({ "Left Leg", "Right Leg" }) do
				local leg = char:FindFirstChild(name)
				if leg and leg:IsA("BasePart") and (not leg.CanCollide or not leg.CanQuery) then
					leg.CanCollide = true
					leg.CanQuery = true
					again += 1
				end
			end
		end
		if again > 0 then
			log(string.format("%s: leg colliders restored %d time(s) after the dressing", char.Name, again))
		end
	end)
	return h
end

local function watch(player)
	local function onCharacter(char)
		local born = os.clock()
		local h = fixRig(char)
		if not h then
			return
		end
		-- Pass 49: repair an off-floor or origin spawn at once, including a join during a save load.
		if needsSpawnFix(char, player) then
			moveToVillage(char)
		end
		-- the spawn fault shows as a death in the first seconds, again and again
		h.Died:Connect(function()
			local rec = deaths[player]
			if not rec or os.clock() - rec.at > SPAM then
				rec = { n = 0, at = os.clock() }
				deaths[player] = rec
			end
			rec.n += 1
			rec.at = os.clock()
			local age = os.clock() - born
			local root = char:FindFirstChild("HumanoidRootPart")
			local where = root and string.format("%.0f,%.0f,%.0f", root.Position.X, root.Position.Y, root.Position.Z) or "no root"
			log(string.format("%s DIED after %.1f s at %s, health %.0f, death #%d in this loop",
				player.Name, age, where, h.Health, rec.n))
			if age <= GRACE then
				local n = (fixes[player] or 0) + 1
				fixes[player] = n
				if n <= MAX_FIXES then
					task.delay(1, function()
						if not player.Parent or player.Character ~= char then
							return
						end
						log(string.format("%s died at spawn (%d of %d), giving a fresh character", player.Name, n, MAX_FIXES))
						pcall(function()
							player:LoadCharacter()
						end)
					end)
				else
					log(string.format("%s: %d spawn deaths, stopped giving fresh characters, the spawn itself needs a look",
						player.Name, n))
				end
			end
		end)
		-- a character that lands outside the world is put back, once
		-- Pass 46: the check stopped after 20 seconds, so a late fall to the void was never caught.
		-- Keep watching while this character is alive.
		task.spawn(function()
			while char.Parent do
				task.wait(0.5)
				local root = char:FindFirstChild("HumanoidRootPart")
				if not root or not char.Parent or (h and h.Health <= 0) then
					return
				end
				-- Hollow Lanterns caves reach y -240; only a fall below -320 is out of the world there.
				local limit = DEAD_LINE
				if workspace:FindFirstChild("HollowRings") or workspace:FindFirstChild("HG_DeepCaverns") or workspace:FindFirstChild("HG_LostMeridian") then
					limit = -320
				end
				if root.Position.Y < limit then
					moveToVillage(char)
					return
				end
			end
		end)
	end

	if player.Character then
		task.defer(onCharacter, player.Character)
	end
	player.CharacterAdded:Connect(onCharacter)
end

function Guard.state(player)
	return { deaths = (deaths[player] or {}).n or 0, fixes = fixes[player] or 0 }
end

function Guard.start()
	if started then
		return
	end
	started = true
	-- Pass 8 round 17: death and fix records belong to one player and are cleared on leave.
	Players.PlayerRemoving:Connect(function(player)
		deaths[player] = nil
		fixes[player] = nil
	end)
	Guard.fixSpawns()
	-- the spawns are fixed once more as each player arrives: a spawn script may have re-enabled one since boot
	Players.PlayerAdded:Connect(function(player)
		Guard.fixSpawns()
		-- Pass 49: map scripts may rebuild the spawn after PlayerAdded; level it again once they are done.
		task.delay(1, Guard.fixSpawns)
		-- Pass 115: a natural respawn does NOT pick a new spawn: it goes back to the spawn the player came in on.
		-- Measured today: the real character came in at 4016,-112,412, the under-map spawn, and every death went
		-- straight back there. Pinning the respawn to the village spawn is what ends the loop.
		local good = villageSpawn()
		if good then
			player.RespawnLocation = good
			log(string.format("%s respawn pinned to %s at %.1f,%.1f,%.1f", player.Name,
				good:GetFullName(), good.Position.X, good.Position.Y, good.Position.Z))
		end
		watch(player)
		log(string.format("%s joined, spawns checked, rig will be repaired on every character", player.Name))
	end)
	for _, player in ipairs(Players:GetPlayers()) do
		watch(player)
	end
	log(string.format("ready: %d player(s) watched, dead line %.0f, grace %.0f s, respawn of a player who dies at spawn on",
		#Players:GetPlayers(), DEAD_LINE, GRACE))
	if RunService:IsStudio() then
		log("Studio: TestHarness still runs as well and turns RequiresNeck off for test characters")
	end
end

return Guard
