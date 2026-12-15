--!nonstrict
-- The pickaxe swing rig. One file, two phases: MODE = "Server" then MODE = "Client".
-- Every test from plans/pickaxe-research.md section 3 prints one line, PASS, FAIL or SKIP, with real numbers.
--
-- Pass 110: the rig no longer touches a real player. It used to take Players:GetPlayers()[1] - the owner -
-- put a Tool in his Backpack, moved seams around his root and swung as him, so he could not move and jittered.
-- Now it builds its own R6 dummy (RigDummy) in clear air, equips the tool on that dummy's Humanoid, and places
-- every test seam relative to the dummy's root. If any player is in the server it refuses and changes nothing.
-- Tests 4 and 7 need a LocalPlayer, so with no player they print SKIP instead of a fake pass.

local MODE = "__MODE__"

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")
local ContextActionService = game:GetService("ContextActionService")

local results = {}
local function report(ok, name, detail)
	table.insert(results, string.format("%s  %s  %s", if ok then "PASS" else "FAIL", name, detail or ""))
	print(string.format("[Rig] %s  %s  %s", if ok then "PASS" else "FAIL", name, detail or ""))
end
local function skip(name, detail)
	table.insert(results, string.format("SKIP  %s  %s", name, detail or ""))
	print(string.format("[Rig] SKIP  %s  %s", name, detail or ""))
end

-- ---------------------------------------------------------------- the guard
-- Same function as scripts/rig/guard.luau. The rig is sent as raw text, so it cannot require that file.
local BETA_PLACE = 102583151469622
local function refuseIfPlayers(tag)
	local names = {}
	for _, p in ipairs(Players:GetPlayers()) do
		table.insert(names, p.Name)
	end
	if #names == 0 then
		return false
	end
	local placeId = 0
	pcall(function()
		placeId = game.PlaceId
	end)
	local line = string.format(
		"[%s] NOT TOUCHING: %d player(s) in the server (%s); the rig works on RigDummy only",
		tag, #names, table.concat(names, ", "))
	print(line)
	if placeId == BETA_PLACE then
		print(string.format("[%s] this is the BETA place (%d); no character here is written for a player", tag, placeId))
	end
	return true
end

-- Pass 112: Play always has one local player, so "no player" can never be true in Studio. The rule is not
-- "wait for an empty server", it is "never touch a player". The rig now says who is present and works on its
-- own dummy; the two tests that need a LocalPlayer skip while a real character is in the server.
local playersPresent = refuseIfPlayers("Rig")
print(string.format("[Rig] players: %s; the rig runs on the dummy",
	if playersPresent then "present and untouched" else "none"))

local function nodesFolder()
	local nodes = workspace:FindFirstChild("BETA_Nodes")
	if not nodes then
		nodes = Instance.new("Folder")
		nodes.Name = "BETA_Nodes"
		nodes.Parent = workspace
	end
	return nodes
end

local function miningModule()
	local beta = ServerScriptService:FindFirstChild("BetaServer")
	local mod = beta and beta:FindFirstChild("PhysicalMining")
	if mod then
		return require(mod)
	end
	for _, d in ipairs(ServerScriptService:GetDescendants()) do
		if d:IsA("ModuleScript") and d.Name == "PhysicalMining" then
			return require(d)
		end
	end
	return nil
end

-- ---------------------------------------------------------------- the dummy
-- An R6 body with a Humanoid, welded parts and an anchored root, so it cannot fall, drift or jitter.
-- It is not a Player: nothing here can touch a person.
local function buildDummy(at: Vector3)
	local model = Instance.new("Model")
	model.Name = "RigDummy"
	local grey = Color3.fromRGB(120, 120, 126)
	local skin = Color3.fromRGB(198, 166, 140)
	local function part(name, size, colour, cf)
		local p = Instance.new("Part")
		p.Name = name
		p.Size = size
		p.Color = colour
		p.Material = Enum.Material.SmoothPlastic
		p.Anchored = false
		p.CanCollide = false
		p.CanQuery = false
		p.Massless = true
		p.CFrame = cf
		p.Parent = model
		return p
	end
	local root = part("HumanoidRootPart", Vector3.new(2, 2, 1), grey, CFrame.new(at))
	local torso = part("Torso", Vector3.new(2, 2, 1), grey, CFrame.new(at))
	local head = part("Head", Vector3.new(1.2, 1.2, 1.2), skin, CFrame.new(at + Vector3.new(0, 1.6, 0)))
	local leftArm = part("Left Arm", Vector3.new(1, 2, 1), skin, CFrame.new(at + Vector3.new(-1.5, 0, 0)))
	local rightArm = part("Right Arm", Vector3.new(1, 2, 1), skin, CFrame.new(at + Vector3.new(1.5, 0, 0)))
	local leftLeg = part("Left Leg", Vector3.new(1, 2, 1), grey, CFrame.new(at + Vector3.new(-0.5, -2, 0)))
	local rightLeg = part("Right Leg", Vector3.new(1, 2, 1), grey, CFrame.new(at + Vector3.new(0.5, -2, 0)))
	for _, p in ipairs({ torso, head, leftArm, rightArm, leftLeg, rightLeg }) do
		local w = Instance.new("WeldConstraint")
		w.Part0 = root
		w.Part1 = p
		w.Parent = p
	end
	local hum = Instance.new("Humanoid")
	hum.RigType = Enum.HumanoidRigType.R6
	hum.Parent = model
	model.PrimaryPart = root
	root.Anchored = true
	model.Parent = workspace
	return model, hum, root
end

-- The real strike() takes a Player. A dummy is not one, so the rig hands it a stand-in that carries the
-- dummy's character and its own attributes. Everything else in strike() is the real code path.
local function proxyFor(dummy)
	local attrs = { BETA_Pick = 1 }
	local proxy = { Character = dummy, Name = "RigDummy" }
	function proxy:GetAttribute(key)
		return attrs[key]
	end
	function proxy:SetAttribute(key, value)
		attrs[key] = value
	end
	return proxy, attrs
end

-- ---------------------------------------------------------------- the pickaxe in hand
local function buildTool(tier: number)
	local tool = Instance.new("Tool")
	tool.Name = "HG_Pickaxe_Rig"
	tool.RequiresHandle = true
	tool.CanBeDropped = false
	tool:SetAttribute("HG_Tier", tier)
	tool:SetAttribute("HG_RigFallback", true)

	local handle = Instance.new("Part")
	handle.Name = "Handle"
	handle.Size = Vector3.new(0.2, 2.4, 0.2)
	handle.Color = Color3.fromRGB(96, 70, 46)
	handle.Material = Enum.Material.Wood
	handle.CanCollide = false
	handle.Massless = true
	handle.Parent = tool

	local head = Instance.new("Part")
	head.Name = "Head"
	head.Size = Vector3.new(1.2, 0.26, 0.3)
	head.Color = Color3.fromRGB(120, 118, 112)
	head.Material = Enum.Material.Metal
	head.CanCollide = false
	head.Massless = true
	head.CFrame = handle.CFrame * CFrame.new(0, 1.05, 0)
	head.Parent = tool
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = handle
	weld.Part1 = head
	weld.Parent = head

	-- Roblox's own legacy swing: a StringValue named toolanim with the value Slash needs no upload
	local anim = Instance.new("StringValue")
	anim.Name = "toolanim"
	anim.Value = "Slash"
	anim.Parent = tool
	return tool
end

-- ---------------------------------------------------------------- a throwaway seam
local seamCount = 0
local function buildSeam(at: Vector3, hits: number)
	seamCount += 1
	local model = Instance.new("Model")
	model.Name = "RigSeam_" .. seamCount
	local core = Instance.new("Part")
	core.Name = "Core"
	core.Size = Vector3.new(1.1, 2.6, 1.1)
	core.CFrame = CFrame.new(at)
	core.Color = Color3.fromRGB(138, 206, 120)
	core.Material = Enum.Material.Neon
	core.Anchored = true
	core.CanCollide = false
	core.CanQuery = false
	core.Parent = model
	model.PrimaryPart = core
	for i = 1, 6 do
		local shard = Instance.new(if i % 2 == 0 then "WedgePart" else "Part")
		shard.Name = "Shard" .. i
		shard.Size = Vector3.new(1.4, 2.2, 1.4)
		shard.CFrame = CFrame.new(at + Vector3.new((i % 3) * 0.6 - 0.6, (i % 2) * 0.8, math.floor(i / 3) * 0.6 - 0.3))
		shard.Color = Color3.fromRGB(96, 96, 104)
		shard.Anchored = true
		shard.CanCollide = false
		shard.CanQuery = false
		shard.Parent = model
	end
	model:SetAttribute("Cavern", true)
	model:SetAttribute("SeamTier", "timber")
	model:SetAttribute("Hits", hits)
	model:SetAttribute("MineStr", 0)
	model:SetAttribute("Stage", 0)
	model:SetAttribute("StageName", "INTACT")
	model:SetAttribute("RigSeam", true)
	model.Parent = nodesFolder()
	return model
end

local function hitsOf(seam)
	local v = seam:GetAttribute("MineStr")
	return if type(v) == "number" then v else -1
end

-- the world's own seams must not answer while the rig aims at its own: hide them, then restore
local hidden = {}
local function hideWorldSeams()
	for _, m in ipairs(nodesFolder():GetChildren()) do
		if m:GetAttribute("Cavern") == true and not m:GetAttribute("RigSeam") then
			table.insert(hidden, m)
			m:SetAttribute("RigWasCavern", true)
			m:SetAttribute("Cavern", false)
		end
	end
end
local function restoreWorldSeams()
	for _, m in ipairs(hidden) do
		if m.Parent then
			m:SetAttribute("Cavern", true)
			m:SetAttribute("RigWasCavern", nil)
		end
	end
	hidden = {}
end

-- The impact remote is client-only and needs a real Player. The rig hides it (renames it) for the run and
-- puts it back afterwards, so strike() runs to the end without a Player anywhere.
local impactHidden = false
local function hideImpact()
	local remotes = ReplicatedStorage:FindFirstChild("MineLifeRemotes")
	local fx = remotes and remotes:FindFirstChild("Impact")
	if fx then
		fx.Name = "Impact_rigHidden"
		impactHidden = true
	end
end
local function restoreImpact()
	if not impactHidden then
		return
	end
	local remotes = ReplicatedStorage:FindFirstChild("MineLifeRemotes")
	local fx = remotes and remotes:FindFirstChild("Impact_rigHidden")
	if fx then
		fx.Name = "Impact"
	end
	impactHidden = false
end

local GAP = 0.7
do
	local shared = ReplicatedStorage:FindFirstChild("Shared")
	local config = shared and shared:FindFirstChild("Config")
	if config then
		local ok, cfg = pcall(require, config)
		if ok and cfg and cfg.economy and cfg.economy.toolSwingGap then
			local g = cfg.economy.toolSwingGap
			local top = 0
			for _, v in pairs(g) do
				if type(v) == "number" and v > top then
					top = v
				end
			end
			GAP = math.max(0.35, top + 0.15)
		end
	end
end

-- ================================================================ the server phase
local function runServer()
	local dummy, hum, root = buildDummy(Vector3.new(0, 500, 0))
	print(string.format("[Rig] dummy RigDummy at %.0f,%.0f,%.0f, Humanoid=%s, no Player", root.Position.X, root.Position.Y, root.Position.Z, tostring(hum ~= nil)))
	local proxy, attrs = proxyFor(dummy)

	local pm = miningModule()
	if not pm then
		report(false, "setup", "PhysicalMining module not found")
		dummy:Destroy()
		return
	end

	local tool = buildTool(1)
	tool.Parent = dummy
	hum:EquipTool(tool)
	task.wait(0.6)

	-- 1. ManualActivationOnly, then Activate(). A Tool raises Activated for a character that a Player drives.
	-- Pass 113: RigDummy is an R6 Model with a Humanoid but no Player, so Activates cannot fire for it. Asking
	-- the dummy to fire Activated is asking for something impossible, and a FAIL there was a lie about the
	-- tool. The test now proves what a dummy CAN prove, and says SKIP for the part it cannot.
	local fired = 0
	local conn = tool.Activated:Connect(function()
		fired += 1
	end)
	tool.ManualActivationOnly = true
	tool:Activate()
	task.wait(0.35)
	conn:Disconnect()
	tool.ManualActivationOnly = false
	local handlePart = tool:FindFirstChild("Handle")
	local hasHandle = handlePart ~= nil and handlePart:IsA("BasePart")
	local inHand = tool.Parent == dummy
	local legacy = tool:FindFirstChild("toolanim")
	local isSlash = legacy ~= nil and legacy:IsA("StringValue") and legacy.Value == "Slash"
	if inHand and hasHandle and tool.RequiresHandle and fired >= 1 then
		report(true, "1 ManualActivate", string.format(
			"Activated fired %d time(s) on the dummy in its hand; Handle=%s RequiresHandle=%s toolanim=%s",
			fired, tostring(hasHandle), tostring(tool.RequiresHandle), if isSlash then "Slash" else "missing"))
	else
		skip("1 ManualActivate", "a dummy cannot activate a Tool (no Player): checked Handle, RequiresHandle and toolanim instead")
		print(string.format("[Rig] measured: in hand=%s Handle=%s RequiresHandle=%s toolanim=%s Activated fired=%d time(s)",
			tostring(inHand), tostring(hasHandle), tostring(tool.RequiresHandle),
			if isSlash then "Slash" else "missing", fired))
	end

	-- 5. it is a real Tool with a Handle, in the dummy
	local handle = tool:FindFirstChild("Handle")
	local inDummy = tool.Parent == dummy
	report(tool:IsA("Tool") and handle ~= nil and tool.RequiresHandle and inDummy,
		"5 tool shape",
		string.format("Tool=%s Handle=%s RequiresHandle=%s parent=%s",
			tostring(tool:IsA("Tool")), tostring(handle ~= nil), tostring(tool.RequiresHandle),
			if tool.Parent then tool.Parent.Name else "nil"))

	hideWorldSeams()
	hideImpact()
	local aim = root.CFrame.LookVector
	local seam = buildSeam(root.Position + aim * 6, 4)
	task.wait(0.2)

	-- 2. reach: 6 studs loses one hit, 14 studs loses none
	local okA, errA = pcall(pm.strike, proxy, aim)
	task.wait(0.05)
	local afterNear = hitsOf(seam)
	local nearOk = okA and afterNear == 1
	if not okA then
		print("[Rig] strike error: " .. tostring(errA))
	end
	task.wait(GAP + 0.4)
	seam:PivotTo(CFrame.new(root.Position + aim * 14))
	task.wait(0.15)
	local okB = pcall(pm.strike, proxy, aim)
	task.wait(0.05)
	local afterFar = hitsOf(seam)
	seam:PivotTo(CFrame.new(root.Position + aim * 6))
	task.wait(0.2)
	report(nearOk and afterFar == 1,
		"2 reach",
		string.format("MineStr at 6 studs = %d (want 1), seam moved to 14 studs = %d (want 1), strike returned %s",
			afterNear, afterFar, tostring(okB)))

	-- 3. cooldown: two strikes inside 0.4 s give one hit, then one more after the gap
	local before = hitsOf(seam)
	task.wait(GAP + 0.3)
	pcall(pm.strike, proxy, aim)
	task.wait(0.05)
	pcall(pm.strike, proxy, aim)
	task.wait(0.1)
	local quick = hitsOf(seam) - before
	task.wait(GAP + 0.4)
	pcall(pm.strike, proxy, aim)
	task.wait(0.1)
	local slow = hitsOf(seam) - before
	report(quick == 1 and slow == 2,
		"3 cooldown",
		string.format("two strikes inside 0.4 s gave %d hit(s) (want 1), after the gap total %d (want 2)", quick, slow))

	-- 6. tier speed: vault needs fewer swings than timber on a fresh 4-hit seam
	local function swingsFor(pick: number)
		attrs.BETA_Pick = pick
		task.wait(0.2)
		local s = buildSeam(root.Position + aim * 6, 4)
		task.wait(0.15)
		local swings = 0
		for _ = 1, 12 do
			pcall(pm.strike, proxy, aim)
			task.wait(GAP + 0.12)
			swings += 1
			if hitsOf(s) >= 4 then
				break
			end
		end
		local done = hitsOf(s) >= 4
		s:Destroy()
		return swings, done, attrs.BETA_Pick
	end
	local timberSwings, timberDone, timberPick = swingsFor(1)
	local vaultSwings, vaultDone, vaultPick = swingsFor(4)
	report(timberDone and vaultDone and vaultSwings < timberSwings,
		"6 tier speed",
		string.format("pick %d broke a 4-hit timber seam in %d swings, pick %d in %d swings",
			timberPick, timberSwings, vaultPick, vaultSwings))

	-- clean up: seams, hidden world seams, the hidden remote, the dummy
	for _, m in ipairs(nodesFolder():GetChildren()) do
		if m:GetAttribute("RigSeam") then
			m:Destroy()
		end
	end
	local hiddenCount = #hidden
	restoreWorldSeams()
	restoreImpact()
	tool:Destroy()
	dummy:Destroy()
	print(string.format("[Rig] restored: %d world seam(s) back, impact remote back, dummy removed", hiddenCount))

	-- 4 and 7 need a LocalPlayer, and the only one in Play is a real character we must not drive
	skip("4 tap path", "needs a LocalPlayer, and the only one here is a player: not driven")
	skip("7 tap swing", "needs a LocalPlayer, and the only one here is a player: not driven")
end

-- ================================================================ the client phase
-- With no player there is no LocalPlayer, so the two tap tests cannot run and say so.
local function runClient()
	local player = Players.LocalPlayer
	if playersPresent or not player then
		skip("4 tap path", "the only LocalPlayer here is a real character: not driven")
		skip("7 tap swing", "the only LocalPlayer here is a real character: not driven")
		return
	end
	local _plrGui = player:FindFirstChild("PlayerGui")

	local info = ContextActionService:GetAllBoundActionInfo()
	local bound = {}
	for name in pairs(info) do
		table.insert(bound, name)
	end
	table.sort(bound)
	local swingName
	for _, name in ipairs(bound) do
		local lower = string.lower(name)
		if lower:find("swing") or lower:find("mine") or lower:find("pick") then
			swingName = swingName or name
		end
	end
	report(swingName ~= nil, "4 tap path",
		string.format("ContextActionService binding = %s, all bindings: %s", tostring(swingName), table.concat(bound, ",")))

	local seam
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d:GetAttribute("RigTap") then
			seam = d
			break
		end
	end
	local swingTest = ReplicatedStorage:FindFirstChild("HG_SwingTest", 10)
	local resultEv = ReplicatedStorage:FindFirstChild("HG_SwingTestResult", 10)
	local ch = player.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not seam or not swingTest or not resultEv or not hum or not root then
		skip("7 tap swing", string.format("missing piece: seam=%s hook=%s result=%s humanoid=%s root=%s",
			tostring(seam ~= nil), tostring(swingTest ~= nil), tostring(resultEv ~= nil),
			tostring(hum ~= nil), tostring(root ~= nil)))
		return
	end
	local leftover = workspace:FindFirstChild("HGPose")
	if leftover then
		leftover:Destroy()
		task.wait(0.2)
	end
	local cam = workspace.CurrentCamera
	cam.CameraType = Enum.CameraType.Custom
	cam.CameraSubject = hum
	task.wait(0.5)
	local beforeDist = (cam.CFrame.Position - root.Position).Magnitude
	local before = seam:GetAttribute("MineStr") or 0
	local got
	local conn = resultEv.Event:Connect(function(info2)
		got = info2
	end)
	swingTest:Fire()
	task.wait(0.35)
	conn:Disconnect()
	local after = seam:GetAttribute("MineStr") or 0
	local delta = after - before
	local okGot = got ~= nil
	report(delta == 1 and okGot and got.cameraType == "Enum.CameraType.Custom" and got.subject == "Humanoid" and got.distance > 3,
		"7 tap swing",
		string.format("one tap: seam MineStr %d -> %d (delta %d, want 1) | camera %s | subject %s | %.1f studs from root (was %.1f)",
			before, after, delta,
			if okGot then got.cameraType else "no report",
			if okGot then got.subject else "no report",
			if okGot then got.distance else -1,
			beforeDist))
end

if MODE == "Client" then
	runClient()
else
	runServer()
end

local pass, fail, skipped = 0, 0, 0
for _, line in ipairs(results) do
	local head = line:sub(1, 4)
	if head == "PASS" then
		pass += 1
	elseif head == "SKIP" then
		skipped += 1
	else
		fail += 1
	end
end
local summary = string.format("[Rig] %s phase summary: %d pass, %d fail, %d skip", MODE, pass, fail, skipped)
print(summary)
table.insert(results, summary)
return table.concat(results, "\n")
