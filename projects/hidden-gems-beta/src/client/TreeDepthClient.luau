--!nonstrict
-- StarterPlayerScripts/BetaClient/TreeDepthClient
-- Pass 102: cheap life for the deep trees, and a rustle that fires on the client's own walk check.
--   sway: each canopy cluster rocks a fraction of a degree on its own slow cycle, and stops when the camera is far
--   falling leaves: a few leaf parts drift down near the player only, and fade before they land
--   rustle: when the player walks under a canopy, the client plays a soft tick, throws a leaf burst and prints it
-- Pass 169: one slow tick at about 8 Hz instead of every frame, a cached canopy list instead of a tag walk
-- every frame, a pooled set of 18 leaf parts instead of new parts per burst, and the rustle sound hangs on
-- its own host part so a destroyed canopy can never take the sound with it.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local CollectionService = game:GetService("CollectionService")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer

local SWAY_NEAR = 130 -- studs: past this, no sway work at all
local UNDER_H = 9 -- studs: horizontal reach of a canopy over the walker
local RUSTLE_GAP = 0.9 -- seconds between rustles
local TICK = 0.12
local LEAF_MAX = 18

local sway = {}
local canopies = {}
local lastLeaf = 0
local lastRustle = 0
local rustles = 0

local function rememberCanopy(p)
	if not (p and p:IsA("BasePart") and p.Parent) then
		return
	end
	if canopies[p] then
		return
	end
	canopies[p] = true
	table.insert(sway, { part = p, base = p.CFrame, amp = 0.35 + math.random() * 0.5, phase = math.random() * math.pi * 2 })
end

local function forgetCanopy(p)
	canopies[p] = nil
	for index = #sway, 1, -1 do
		if sway[index].part == p then
			table.remove(sway, index)
		end
	end
end

local function collect()
	for _, p in ipairs(CollectionService:GetTagged("TreeCanopy")) do
		rememberCanopy(p)
	end
	print(string.format("[Trees] client: %d canopy parts sway within %.0f studs", #sway, SWAY_NEAR))
end

local function prune()
	for index = #sway, 1, -1 do
		local p = sway[index].part
		if not p.Parent then
			canopies[p] = nil
			table.remove(sway, index)
		end
	end
end

collect()
CollectionService:GetInstanceAddedSignal("TreeCanopy"):Connect(rememberCanopy)
CollectionService:GetInstanceRemovedSignal("TreeCanopy"):Connect(forgetCanopy)

-- the nearest canopy above the walker, by the tree base stored on each cluster; reads the cached list only
local function canopyOver(root)
	local best, bestD = nil, UNDER_H
	for p in pairs(canopies) do
		if p.Parent then
			local attr = p:GetAttribute("HG_TreeBase")
			local b = if typeof(attr) == "Vector3" and attr.X == attr.X and math.abs(attr.X) ~= math.huge and attr.Y == attr.Y and math.abs(attr.Y) ~= math.huge and attr.Z == attr.Z and math.abs(attr.Z) ~= math.huge then attr else p.Position
			local dxz = Vector2.new(b.X - root.Position.X, b.Z - root.Position.Z).Magnitude
			-- the canopy must be over the walker's head, whatever the ground height is
			if dxz < bestD and p.Position.Y > root.Position.Y + 2 then
				best, bestD = p, dxz
			end
		end
	end
	return best
end

-- Pass 169: 18 leaf slots made once and parked out of sight; a burst only moves and tweens a free slot.
local leafFolder = nil
local leaves = {}
local leafCursor = 0

local function ensureLeaves()
	if leafFolder and leafFolder.Parent and #leaves == LEAF_MAX then
		return leaves
	end
	leafFolder = workspace:FindFirstChild("HG_TreeLeaves")
	if not leafFolder then
		leafFolder = Instance.new("Folder")
		leafFolder.Name = "HG_TreeLeaves"
		leafFolder.Parent = workspace
	end
	leaves = {}
	for i = 1, LEAF_MAX do
		local leaf = Instance.new("Part")
		leaf.Name = "Leaf"
		leaf.Size = Vector3.new(0.5, 0.12, 0.36)
		leaf.Color = Color3.fromRGB(126, 148, 84)
		leaf.Material = Enum.Material.LeafyGrass
		leaf.Anchored = true
		leaf.CanCollide = false
		leaf.CanQuery = false
		leaf.CanTouch = false
		leaf.CastShadow = false
		leaf.Transparency = 1
		leaf.CFrame = CFrame.new(0, -500, 0)
		leaf.Parent = leafFolder
		table.insert(leaves, { part = leaf, token = 0, tween = nil })
	end
	return leaves
end

local function burst(at, n)
	local pool = ensureLeaves()
	for _ = 1, n do
		leafCursor = leafCursor % #pool + 1
		local slot = pool[leafCursor]
		local leaf = slot.part
		slot.token += 1
		local token = slot.token
		if slot.tween then
			slot.tween:Cancel()
			slot.tween = nil
		end
		leaf.Size = Vector3.new(0.5, 0.12, 0.36)
		leaf.Transparency = 0
		leaf.CFrame = CFrame.new(at + Vector3.new(math.random(-3, 3), math.random(-1, 2), math.random(-3, 3)))
			* CFrame.Angles(math.random() * 3, math.random() * 3, math.random() * 3)
		local target = leaf.CFrame * CFrame.new(math.random(-2, 2), -7, math.random(-2, 2)) * CFrame.Angles(1, 1, 0)
		slot.tween = TweenService:Create(leaf, TweenInfo.new(2.2, Enum.EasingStyle.Sine), {
			CFrame = target,
			Transparency = 1,
			Size = Vector3.new(0.12, 0.03, 0.08),
		})
		slot.tween:Play()
		task.delay(2.4, function()
			if slot.token == token then
				leaf.Transparency = 1
				leaf.CFrame = CFrame.new(0, -500, 0)
			end
		end)
	end
end

-- Pass 169: the rustle Sound hangs on its own invisible host part, so a canopy that is removed later cannot
-- destroy the sound while it is playing.
local rustleHost = Instance.new("Part")
rustleHost.Name = "HG_TreeRustleHost"
rustleHost.Size = Vector3.new(0.1, 0.1, 0.1)
rustleHost.Transparency = 1
rustleHost.Anchored = true
rustleHost.CanCollide = false
rustleHost.CanQuery = false
rustleHost.CanTouch = false
rustleHost.CastShadow = false
rustleHost.Parent = workspace
local rustle = Instance.new("Sound")
rustle.Name = "TreeRustle"
rustle.SoundId = "rbxassetid://6895079853" -- the project's own soft tick, slowed and quiet
rustle.Volume = 0.25
rustle.PlaybackSpeed = 0.65
rustle.Parent = rustleHost

local clock = 0
local acc = 0
local lastPos = nil
local lastRoot = nil

local function tick(dt)
	clock += dt
	local cam = workspace.CurrentCamera
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if root and not root:IsA("BasePart") then
		root = nil
	end
	if not cam or not root then
		lastPos = nil
		lastRoot = nil
		return
	end
	if lastRoot ~= root then
		lastRoot = root
		lastPos = nil
	end
	local camPos = cam.CFrame.Position
	prune()

	-- sway, near only
	for _, m in ipairs(sway) do
		local p = m.part
		if (p.Position - camPos).Magnitude < SWAY_NEAR then
			local s = math.sin(clock * 0.35 + m.phase)
			p.CFrame = m.base * CFrame.Angles(math.rad(s * m.amp * 0.5), 0, math.rad(math.cos(clock * 0.27 + m.phase) * m.amp * 0.4))
		end
	end

	-- the walk check: under a canopy and moving. MoveDirection stays 0 for a server MoveTo here, so the
	-- client measures how far the root actually travelled this tick and calls that a walk above 3 studs a second.
	local hum = char:FindFirstChildOfClass("Humanoid")
	local moved = 0
	if lastPos then
		moved = (root.Position - lastPos).Magnitude / math.max(dt, 1 / 240)
	end
	lastPos = root.Position
	local moving = hum and hum.Health > 0 and (hum.MoveDirection.Magnitude > 0.1 or moved > 3)
	if moving and clock - lastRustle > RUSTLE_GAP then
		local canopy = canopyOver(root)
		if canopy then
			lastRustle = clock
			rustles += 1
			rustleHost.Position = canopy.Position
			rustle:Play()
			burst(root.Position + Vector3.new(0, 7, 0), 5)
			print(string.format("[Trees] rustle %d: walked under a canopy at %.0f, %.0f, %.0f at %.0f studs a second, burst 5 leaves, hp %.0f",
				rustles, root.Position.X, root.Position.Y, root.Position.Z, moved, hum.Health))
		end
	end

	-- falling leaves, near only, low rate
	if clock - lastLeaf > 0.55 then
		lastLeaf = clock
		local near = canopyOver(root)
		local base = near and near:GetAttribute("HG_TreeBase")
		local at = if typeof(base) == "Vector3" then base + Vector3.new(0, 14, 0)
			elseif near then near.Position + Vector3.new(0, 14, 0)
			else root.Position + Vector3.new(0, 12, 0)
		if (at - root.Position).Magnitude < 34 then
			burst(at, 1)
		end
	end
end

RunService.Heartbeat:Connect(function(dt)
	acc += dt
	if acc < TICK then
		return
	end
	local step = acc
	acc = 0
	tick(step)
end)

return "TreeDepthClient ready"
