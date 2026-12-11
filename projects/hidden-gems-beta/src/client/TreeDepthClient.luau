--!nonstrict
-- StarterPlayerScripts/BetaClient/TreeDepthClient
-- Pass 101: cheap life for the deep trees.
--   sway: each canopy cluster rocks a fraction of a degree on its own slow cycle, and stops when the camera is far
--   falling leaves: a few leaf parts drift down near the player only, and fade before they land
--   rustle: a short soft tick and a small leaf burst when the player walks under a canopy

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local CollectionService = game:GetService("CollectionService")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer

local SWAY_NEAR = 130 -- studs: past this, no sway work at all
local LEAF_NEAR = 34
local RUSTLE_TICK = 0.7

local sway = {}
local phase = {}
local lastLeaf = 0
local lastRustle = 0
local leafCount = 0

local function collect()
	sway = {}
	for _, p in ipairs(CollectionService:GetTagged("TreeCanopy")) do
		if p:IsA("BasePart") and p.Parent then
			table.insert(sway, { part = p, base = p.CFrame, amp = 0.35 + math.random() * 0.5 })
		end
	end
	print(string.format("[Trees] sway parts: %d (near %.0f studs only)", #sway, SWAY_NEAR))
end

collect()
CollectionService:GetInstanceAddedSignal("TreeCanopy"):Connect(function(p)
	if p:IsA("BasePart") then
		table.insert(sway, { part = p, base = p.CFrame, amp = 0.35 + math.random() * 0.5 })
	end
end)

local function underCanopy(root)
	local canopy = workspace:FindFirstChild("HG_TreeDepth")
	if not canopy then
		return nil
	end
	for _, p in ipairs(CollectionService:GetTagged("TreeCanopy")) do
		if p:IsA("BasePart") then
			local d = p.Position - root.Position
			if math.abs(d.Y) < 16 and Vector2.new(d.X, d.Z).Magnitude < 9 then
				return p
			end
		end
	end
	return nil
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
rustle.SoundId = "rbxassetid://6895079853" -- the project's own soft tick, pitched low and quiet
rustle.Volume = 0.18
rustle.PlaybackSpeed = 0.7
rustle.Parent = workspace

local clock = 0
RunService.Heartbeat:Connect(function(dt)
	clock += dt
	local cam = workspace.CurrentCamera
	if not cam then
		return
	end
	local camPos = cam.CFrame.Position
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not root then
		return
	end

	-- sway, near only
	for _, m in ipairs(sway) do
		local p = m.part
		if p.Parent then
			local d = (p.Position - camPos).Magnitude
			if d < SWAY_NEAR then
				local ph = phase[p] or 0
				local s = math.sin(clock * 0.35 + ph)
				-- a fraction of a degree, so it reads as life, not wind
				p.CFrame = m.base * CFrame.Angles(math.rad(s * m.amp * 0.5), 0, math.rad(math.cos(clock * 0.27 + ph) * m.amp * 0.4))
			end
		end
	end

	-- falling leaves, near only, low rate
	if clock - lastLeaf > 0.55 then
		lastLeaf = clock
		local near = underCanopy(root)
		local at = (near and near.Position) or (root.Position + Vector3.new(0, 12, 0))
		if (at - root.Position).Magnitude < LEAF_NEAR then
			burst(at, 1)
		end
	end

	-- rustle when walking under a canopy
	local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if hum and hum.MoveDirection.Magnitude > 0.1 and clock - lastRustle > RUSTLE_TICK then
		local canopy = underCanopy(root)
		if canopy then
			lastRustle = clock
			rustle.CFrame = CFrame.new(canopy.Position - Vector3.new(0, 2, 0))
			rustle:Play()
			burst(canopy.Position - Vector3.new(0, 3, 0), 4)
			player:SetAttribute("Tree_RustleAt", os.clock())
		end
	end
end)

-- a stable per-part phase so neighbours are never in step
task.spawn(function()
	while true do
		for _, p in ipairs(CollectionService:GetTagged("TreeCanopy")) do
			if not phase[p] then
				phase[p] = math.random() * math.pi * 2
			end
		end
		task.wait(5)
	end
end)

return "TreeDepthClient ready"
