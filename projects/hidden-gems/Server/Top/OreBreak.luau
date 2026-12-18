-- OreBreak: the last stage of an ore node (PASS 181). The node does not vanish in one step.
-- A low stump of the same part stays at the base, the top breaks into big light slabs, and the slabs
-- tumble, land, sit, and fade. Look and sound only: no Shards, no hit count, no respawn change.

local TweenService = game:GetService("TweenService")
local RunService = game:GetService("RunService")

local OreBreak = {}

local STUMP_PART = 0.3    -- the stump is 30 per cent of the rock height
local PIECES = 3          -- big slabs that break off the top
local PIECE_PART = 0.38   -- each slab is about a third of the rock, a little more so it reads
local TUMBLE = 1.0        -- seconds of fall and spin
local SIT = 3.0           -- seconds on the ground before the fade starts
local FADE = 0.5          -- seconds of the fade
local STUMP_LIFE = 2.0    -- seconds the stump stays
local CREAM = Color3.fromRGB(150, 142, 132) -- pass 2: warm muted rock so break chunks stay under the 0.60 cap
local THUD = "rbxassetid://6895079853"

OreBreak.pieces = PIECES
OreBreak.tumble = TUMBLE
OreBreak.sit = SIT
OreBreak.fade = FADE
OreBreak.stump = STUMP_LIFE

local folder
local function holder()
	if folder and folder.Parent then
		return folder
	end
	folder = workspace:FindFirstChild("HG_OreBreak")
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "HG_OreBreak"
		folder.Parent = workspace
	end
	return folder
end

-- the body of the node: the big dark part, never the trigger and never the bright vein
local function bodyOf(node)
	if typeof(node) ~= "Instance" then
		return nil
	end
	local trigger = node:FindFirstChild("Trigger")
	local best
	for _, p in ipairs(node:GetChildren()) do
		if p:IsA("BasePart") and p ~= trigger and p.Transparency < 1 and not string.find(p.Name, "Crystal", 1, true) then
			local slate = p.Material == Enum.Material.Slate
			if not best or (slate and best.Material ~= Enum.Material.Slate) or (slate == (best.Material == Enum.Material.Slate) and p.Size.Y > best.Size.Y) then
				best = p
			end
		end
	end
	return best
end

local function plain(p, colour)
	if typeof(p) ~= "Instance" or not p:IsA("BasePart") or typeof(colour) ~= "Color3" then
		return p
	end
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Color = colour
	p.Material = Enum.Material.Slate
	return p
end

-- one heavy low thud when the slabs land. A modest volume, one sound, and it cleans itself up.
local function thud(at)
	local anchor = Instance.new("Part")
	anchor.Name = "Thud"
	anchor.Size = Vector3.new(0.2, 0.2, 0.2)
	anchor.Transparency = 1
	anchor.Anchored = true
	anchor.CanCollide = false
	anchor.CanQuery = false
	anchor.CanTouch = false
	anchor.CastShadow = false
	anchor.CFrame = CFrame.new(at)
	anchor.Parent = holder()
	local s = Instance.new("Sound")
	s.SoundId = THUD
	s.Volume = 0.32
	s.PlaybackSpeed = 0.55
	s.RollOffMaxDistance = 70
	s.Parent = anchor
	s:Play()
	task.delay(2.5, function()
		if anchor.Parent then anchor:Destroy() end
	end)
end

local function tumble(slab, from, land, spin, seconds, onLand)
	local stepSeconds = if type(seconds) == "number" and seconds == seconds and seconds > 0 and seconds ~= math.huge then seconds else TUMBLE
	if typeof(slab) ~= "Instance" or typeof(from) ~= "CFrame" or typeof(land) ~= "CFrame" or typeof(spin) ~= "Vector3" then
		return
	end
	local start = os.clock()
	while true do
		local t = (os.clock() - start) / stepSeconds
		if t >= 1 or not slab.Parent then
			break
		end
		local eased = t * t
		local pos = from.Position:Lerp(land.Position, eased) + Vector3.new(0, math.sin(t * math.pi) * 0.8, 0)
		slab.CFrame = CFrame.new(pos) * CFrame.Angles(spin.X * t, spin.Y * t, spin.Z * t) * land.Rotation
		RunService.Heartbeat:Wait()
	end
	if slab.Parent then
		slab.CFrame = land
		if onLand then
			onLand()
		end
	end
end

local active = {}

-- cut: build the stump and the slabs at the node and let them fall. Returns the numbers, never a reward.
function OreBreak.cut(node)
	if typeof(node) ~= "Instance" then
		return nil
	end
	local rock = bodyOf(node)
	if not rock then
		return nil
	end
	OreBreak.clear(node)
	local group = Instance.new("Folder")
	group.Name = "Break_" .. node.Name
	group.Parent = holder()
	active[node] = group

	-- the stump: the same part, its mesh pressed down, its colour and its texture unchanged
	local height = rock.Size.Y * STUMP_PART
	local bottom = rock.Position.Y - rock.Size.Y / 2
	local stump = rock:Clone()
	stump.Name = "OreStump"
	for _, c in ipairs(stump:GetChildren()) do
		if c:IsA("WeldConstraint") or c:IsA("JointInstance") or c:IsA("BillboardGui") then
			c:Destroy()
		end
	end
	local mesh = stump:FindFirstChildOfClass("SpecialMesh")
	if mesh then
		mesh.Scale = Vector3.new(mesh.Scale.X, mesh.Scale.Y * STUMP_PART, mesh.Scale.Z)
	end
	stump.Size = Vector3.new(rock.Size.X, height, rock.Size.Z)
	stump.CFrame = CFrame.new(rock.Position.X, bottom + height / 2, rock.Position.Z) * rock.CFrame.Rotation
	stump.Anchored = true
	stump.CanCollide = rock.CanCollide
	stump.CanQuery = false
	stump.CanTouch = false
	stump.Transparency = 0
	stump.Parent = group

	-- the splintered lighter top: one pale cap and two thin shards
	local top = plain(Instance.new("Part"), CREAM)
	top.Name = "StumpTop"
	top.Size = Vector3.new(rock.Size.X * 0.9, 0.16, rock.Size.Z * 0.9)
	top.CFrame = stump.CFrame * CFrame.new(0, height / 2 + 0.07, 0)
	top.Parent = group
	for i = 1, 1 do
		local shard = plain(Instance.new("Part"), CREAM)
		shard.Name = "Splinter"
		shard.Size = Vector3.new(0.16, 0.34 + i * 0.1, rock.Size.Z * 0.28)
		shard.CFrame = stump.CFrame * CFrame.new((i * 2 - 3) * rock.Size.X * 0.18, height / 2 + 0.2, 0)
			* CFrame.Angles(math.rad(-14 + i * 10), math.rad(20 * i), math.rad(10 - i * 12))
		shard.Parent = group
	end

	-- the slabs: light boxes off the top, big enough to read against the rock and the ground
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { node, group }
	params.IgnoreWater = true
	params.RespectCanCollide = true
	local slabs = {}
	for i = 1, PIECES do
		local slab = plain(Instance.new("Part"), CREAM)
		slab.Name = "OreSlab"
		slab.Size = Vector3.new(rock.Size.X * PIECE_PART, rock.Size.Y * (PIECE_PART + 0.1), rock.Size.Z * PIECE_PART)
		local angle = (i - 1) * (math.pi * 2 / PIECES) + math.random() * 0.5
		local reach = rock.Size.X * 0.3
		local from = CFrame.new(rock.Position + Vector3.new(math.cos(angle) * reach, rock.Size.Y * 0.24, math.sin(angle) * reach))
			* CFrame.Angles(math.random() * 0.6, angle, math.random() * 0.6)
		slab.CFrame = from
		slab.Parent = group
		local hit = workspace:Raycast(from.Position + Vector3.new(0, 1, 0), Vector3.new(0, -40, 0), params)
		local ground = if hit then hit.Position.Y else bottom
		local land = CFrame.new(from.Position.X + math.cos(angle) * (rock.Size.X * 0.9),
			ground + slab.Size.Y / 2 + 0.02,
			from.Position.Z + math.sin(angle) * (rock.Size.X * 0.9))
			* CFrame.Angles(math.random() * 0.3 - 0.15, angle + math.random(), math.random() * 0.3 - 0.15)
		table.insert(slabs, { part = slab, from = from, land = land, spin = Vector3.new(
			(math.random() - 0.5) * 9, (math.random() - 0.5) * 9, (math.random() - 0.5) * 9),
			delay = (i - 1) * 0.06 })
	end

	task.spawn(function()
		local landed = 0
		for _, entry in ipairs(slabs) do
			task.spawn(function()
				if entry.delay > 0 then
					task.wait(entry.delay)
				end
				tumble(entry.part, entry.from, entry.land, entry.spin, TUMBLE, function()
					landed += 1
					if landed == 1 then
						thud(entry.land.Position)
					end
				end)
			end)
		end
		-- the slabs sit, then fade: 3 seconds on the ground, half a second of fade
		task.wait(TUMBLE + SIT)
		for _, entry in ipairs(slabs) do
			if entry.part.Parent then
				TweenService:Create(entry.part, TweenInfo.new(FADE), { Transparency = 1 }):Play()
			end
		end
		task.wait(FADE + 0.05)
		if group.Parent then
			group:Destroy()
		end
		if active[node] == group then
			active[node] = nil
		end
	end)

	-- the stump stays 2 seconds, then it goes too, and the node waits for its own respawn timer
	task.delay(STUMP_LIFE, function()
		if not stump.Parent then
			return
		end
		local parts = {}
		for _, c in ipairs(group:GetChildren()) do
			if c:IsA("BasePart") and c.Name ~= "OreSlab" and c.Name ~= "Thud" then
				table.insert(parts, c)
			end
		end
		for _, p in ipairs(parts) do
			TweenService:Create(p, TweenInfo.new(0.3), { Transparency = 1 }):Play()
		end
		task.delay(0.35, function()
			for _, p in ipairs(parts) do
				if p.Parent then p:Destroy() end
			end
		end)
	end)

	return { pieces = PIECES, tumble = TUMBLE, sit = SIT, fade = FADE, stump = STUMP_LIFE, height = height }
end

-- a respawned node must not find old pieces under it
function OreBreak.clear(node)
	if node == nil then
		return
	end
	local group = active[node]
	active[node] = nil
	if typeof(group) == "Instance" and group.Parent then
		group:Destroy()
	end
end

return OreBreak

