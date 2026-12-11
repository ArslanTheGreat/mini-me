--!nonstrict
-- StarterPlayerScripts/BetaClient/TreeDepthClient
-- Pass 102: cheap life for the deep trees, and a rustle that fires on the client's own walk check.
--   sway: each canopy cluster rocks a fraction of a degree on its own slow cycle, and stops when the camera is far
--   falling leaves: a few leaf parts drift down near the player only, and fade before they land
--   rustle: when the player walks under a canopy, the client plays a soft tick, throws a leaf burst and prints it

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local CollectionService = game:GetService("CollectionService")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer

local SWAY_NEAR = 130 -- studs: past this, no sway work at all
local UNDER_H = 9 -- studs: horizontal reach of a canopy over the walker
local RUSTLE_GAP = 0.9 -- seconds between rustles

local sway = {}
local phase = {}
local lastLeaf = 0
local lastRustle = 0
local leafCount = 0
local rustles = 0

local function collect()
	local n = 0
	for _, p in ipairs(CollectionService:GetTagged("TreeCanopy")) do
		if p:IsA("BasePart") and p.Parent then
			table.insert(sway, { part = p, base = p.CFrame, amp = 0.35 + math.random() * 0.5 })
			phase[p] = math.random() * math.pi * 2
			n += 1
		end
	end
	print(string.format("[Trees] client: %d canopy parts sway within %.0f studs", n, SWAY_NEAR))
end

collect()
CollectionService:GetInstanceAddedSignal("TreeCanopy"):Connect(function(p)
	if p:IsA("BasePart") then
		table.insert(sway, { part = p, base = p.CFrame, amp = 0.35 + math.random() * 0.5 })
		phase[p] = math.random() * math.pi * 2
	end
end)

-- the nearest canopy above the walker, by the tree base stored on each cluster
local function canopyOver(root)
	local best, bestD = nil, UNDER_H
	for _, p in ipairs(CollectionService:GetTagged("TreeCanopy")) do
		if p:IsA("BasePart") and p.Parent then
			local b = p:GetAttribute("HG_TreeBase") or p.Position
			local dxz = Vector2.new(b.X - root.Position.X, b.Z - root.Position.Z).Magnitude
			-- the canopy must be over the walker's head, whatever the ground height is
			if dxz < bestD and p.Position.Y > root.Position.Y + 2 then
				best, bestD = p, dxz
			end
		end
	end
	return best
end

local function burst(at, n)
	for i = 1, n do
		if leafCount > 18 then
			break
		end
		leafCount += 1
		local leaf = Instance.new("Part")
		leaf.Name = "Leaf"
		leaf.Size = Vector3.new(0.5, 0.12, 0.36)
		leaf.Color = Color3.fromRGB(126, 148, 84)
		leaf.Material = Enum.Material.LeafyGrass
		leaf.Anchored = true
		leaf.CanCollide = false
		leaf.CanQuery = false
		leaf.CastShadow = false
		leaf.CFrame = CFrame.new(at + Vector3.new(math.random(-3, 3), math.random(-1, 2), math.random(-3, 3)))
			* CFrame.Angles(math.random() * 3, math.random() * 3, math.random() * 3)
		leaf.Parent = workspace
		local target = leaf.CFrame * CFrame.new(math.random(-2, 2), -7, math.random(-2, 2)) * CFrame.Angles(1, 1, 0)
		TweenService:Create(leaf, TweenInfo.new(2.2, Enum.EasingStyle.Sine), {
			CFrame = target,
			Transparency = 1,
			Size = Vector3.new(0.12, 0.03, 0.08),
		}):Play()
		task.delay(2.4, function()
			leaf:Destroy()
			leafCount -= 1
		end)
	end
end

local rustle = Instance.new("Sound")
rustle.Name = "TreeRustle"
rustle.SoundId = "rbxassetid://6895079853" -- the project's own soft tick, slowed and quiet
rustle.Volume = 0.25
rustle.PlaybackSpeed = 0.65
rustle.Parent = workspace

local clock = 0
local lastPos = nil
RunService.Heartbeat:Connect(function(dt)
	clock += dt
	local cam = workspace.CurrentCamera
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not cam or not root then
		return
	end
	local camPos = cam.CFrame.Position

	-- sway, near only
	for _, m in ipairs(sway) do
		local p = m.part
		if p.Parent then
			if (p.Position - camPos).Magnitude < SWAY_NEAR then
				local ph = phase[p] or 0
				local s = math.sin(clock * 0.35 + ph)
				p.CFrame = m.base * CFrame.Angles(math.rad(s * m.amp * 0.5), 0, math.rad(math.cos(clock * 0.27 + ph) * m.amp * 0.4))
			end
		end
	end

	-- the walk check: under a canopy and moving. MoveDirection stays 0 for a server MoveTo here, so the
	-- client measures how far the root actually travelled this frame and calls that a walk above 3 studs a second.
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
			-- a Sound has no CFrame: it is heard from the part it hangs on, so it hangs on the canopy
			rustle.Parent = canopy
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
		local at = (near and (near:GetAttribute("HG_TreeBase") + Vector3.new(0, 14, 0))) or (root.Position + Vector3.new(0, 12, 0))
		if (at - root.Position).Magnitude < 34 then
			burst(at, 1)
		end
	end
end)

return "TreeDepthClient ready"
