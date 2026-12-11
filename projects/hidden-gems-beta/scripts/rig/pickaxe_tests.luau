--!nonstrict
-- The pickaxe swing rig. One file, two phases: MODE = "Server" then MODE = "Client".
-- Every test from plans/pickaxe-research.md section 3 prints one line, PASS or FAIL, with the real numbers.
-- It builds its own test seams under workspace.BETA_Nodes, never touches a character that is not the test one,
-- and restores the player's tool, pick tier and every seam attribute it changed before it exits.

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

local testPlayer = Players:GetPlayers()[1]
local names = {}
for _, p in ipairs(Players:GetPlayers()) do
	table.insert(names, p.Name)
end
print("[Rig] players: " .. table.concat(names, ", "))
if not testPlayer then
	print("[Rig] FAIL  setup  no player in the session, nothing to test")
	return "FAIL setup no player"
end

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

local function rootOf(player)
	local ch = player.Character
	return ch and ch:FindFirstChild("HumanoidRootPart"), ch and ch:FindFirstChildOfClass("Humanoid")
end

-- ---------------------------------------------------------------- the pickaxe in hand
local function findTool(player)
	local ch = player.Character
	local places = { player:FindFirstChildOfClass("Backpack"), ch }
	for _, place in ipairs(places) do
		if place then
			for _, t in ipairs(place:GetChildren()) do
				if t:IsA("Tool") and (t:GetAttribute("HG_Tier") or t.Name:find("Pick") or t.Name:find("pick")) then
					return t
				end
			end
		end
	end
	return nil
end

local function backpackOf()
	local bp = testPlayer:FindFirstChildOfClass("Backpack")
	if not bp then
		bp = Instance.new("Backpack")
		bp.Parent = testPlayer
	end
	return bp
end

-- A stand-in pickaxe so the rig can run before the real one lands: a real Tool, one part named Handle.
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

	tool.Parent = backpackOf()
	return tool
end

local function ensureTool(tier: number)
	local tool = findTool(testPlayer)
	if tool then
		return tool, "found"
	end
	return buildTool(tier), "rig fallback"
end

local function equip(tool)
	local _, hum = rootOf(testPlayer)
	if hum then
		hum:EquipTool(tool)
	end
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

local function strike(aim: Vector3)
	local pm = miningModule()
	if not pm then
		return false, "PhysicalMining module not found"
	end
	local ok, ret = pcall(pm.strike, testPlayer, aim)
	return ok, ret
end

-- the world's own seams must not answer while the rig aims at its own: hide them, then restore
local hidden = {}
local function hideWorldSeams()
	for _, m in ipairs(nodesFolder():GetChildren()) do
		if m:GetAttribute("Cavern") == true and not m:GetAttribute("RigSeam") then
			table.insert(hidden, m)
			m:SetAttribute("Cavern", false)
		end
	end
end
local function restoreWorldSeams()
	for _, m in ipairs(hidden) do
		if m.Parent then
			m:SetAttribute("Cavern", true)
		end
	end
	hidden = {}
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
	local root, hum = rootOf(testPlayer)
	if not root or not hum then
		report(false, "setup", "the test character has no HumanoidRootPart")
		return table.concat(results, "\n")
	end

	local tierBefore = testPlayer:GetAttribute("BETA_Pick")
	local tool, how = ensureTool(if type(tierBefore) == "number" then math.floor(tierBefore) else 1)
	equip(tool)
	task.wait(0.6)

	-- 1. ManualActivationOnly, then Activate(): Activated exactly once, and a swing proof
	local fired = 0
	local conn = tool.Activated:Connect(function()
		fired += 1
	end)
	tool.ManualActivationOnly = true
	tool:Activate()
	task.wait(0.35)
	conn:Disconnect()
	tool.ManualActivationOnly = false
	local legacy = tool:FindFirstChild("toolanim")
	local proof = if legacy and legacy:IsA("StringValue") and legacy.Value == "Slash"
		then "proof: toolanim StringValue = Slash (legacy swing, no upload)"
		else "proof: no animation track or toolanim found"
	report(fired == 1, "1 ManualActivate", string.format("Activated fired %d time(s); %s", fired, proof))

	-- 5. it is a real Tool with a Handle, in the character
	local handle = tool:FindFirstChild("Handle")
	local inChar = tool.Parent == testPlayer.Character
	report(tool:IsA("Tool") and handle ~= nil and tool.RequiresHandle and inChar,
		"5 tool shape",
		string.format("Tool=%s Handle=%s RequiresHandle=%s parent=%s",
			tostring(tool:IsA("Tool")), tostring(handle ~= nil), tostring(tool.RequiresHandle),
			if tool.Parent then tool.Parent.Name else "nil"))
	if tool:GetAttribute("HG_RigFallback") then
		print("[Rig] note: no real pickaxe was in the Backpack, so the rig used its own fallback Tool")
	end

	hideWorldSeams()
	local aim = (root :: BasePart).CFrame.LookVector
	local seam = buildSeam((root :: BasePart).Position + aim * 6, 4)
	task.wait(0.2)

	-- 2. reach: 6 studs loses one hit, 14 studs loses none
	local okA, errA = strike(aim)
	task.wait(0.05)
	local afterNear = hitsOf(seam)
	local nearOk = okA and afterNear == 1
	if not okA then
		print("[Rig] strike error: " .. tostring(errA))
	end
	-- the seam moves 14 studs out, not the player: the world pulls a moved player back to the village,
	-- so moving the player would test the pull, not the reach
	task.wait(GAP + 0.4)
	seam:PivotTo(CFrame.new((root :: BasePart).Position + aim * 14))
	task.wait(0.15)
	local okB = strike(aim)
	task.wait(0.05)
	local afterFar = hitsOf(seam)
	seam:PivotTo(CFrame.new((root :: BasePart).Position + aim * 6))
	task.wait(0.2)
	report(nearOk and afterFar == 1,
		"2 reach",
		string.format("MineStr at 6 studs = %d (want 1), seam moved to 14 studs = %d (want 1), strike returned %s",
			afterNear, afterFar, tostring(okB)))

	-- 3. cooldown: two strikes inside 0.4 s give one hit, then one more after the gap
	local before = hitsOf(seam)
	task.wait(GAP + 0.3)
	strike(aim)
	task.wait(0.05)
	strike(aim)
	task.wait(0.1)
	local quick = hitsOf(seam) - before
	task.wait(GAP + 0.4)
	strike(aim)
	task.wait(0.1)
	local slow = hitsOf(seam) - before
	report(quick == 1 and slow == 2,
		"3 cooldown",
		string.format("two strikes inside 0.4 s gave %d hit(s) (want 1), after the gap total %d (want 2)", quick, slow))

	-- 6. tier speed: vault needs fewer swings than timber on a fresh 4-hit seam
	local function swingsFor(pick: number)
		-- the server may re-stamp her pick from gear, so set it, read it back, and keep setting until it sticks
		local effective = pick
		for _ = 1, 25 do
			testPlayer:SetAttribute("BETA_Pick", pick)
			task.wait(0.12)
			local now = testPlayer:GetAttribute("BETA_Pick")
			effective = if type(now) == "number" then math.floor(now) else pick
			if effective == pick then
				break
			end
		end
		task.wait(0.2)
		local s = buildSeam((root :: BasePart).Position + aim * 6, 4)
		task.wait(0.15)
		local swings = 0
		for _ = 1, 12 do
			local ok = strike(aim)
			task.wait(GAP + 0.12)
			swings += 1
			if hitsOf(s) >= 4 then
				break
			end
			if not ok and swings > 8 then
				break
			end
		end
		local done = hitsOf(s) >= 4
		s:Destroy()
		return swings, done, effective
	end
	local timberSwings, timberDone, timberPick = swingsFor(1)
	local vaultSwings, vaultDone, vaultPick = swingsFor(4)
	report(timberDone and vaultDone and vaultSwings < timberSwings,
		"6 tier speed",
		string.format("pick %d broke a 4-hit timber seam in %d swings, pick %d in %d swings",
			timberPick, timberSwings, vaultPick, vaultSwings))
	testPlayer:SetAttribute("BETA_Pick", tierBefore)

	-- clean up
	for _, m in ipairs(nodesFolder():GetChildren()) do
		if m:GetAttribute("RigSeam") then
			m:Destroy()
		end
	end
	local hiddenCount = #hidden
	restoreWorldSeams()
	if tool:GetAttribute("HG_RigFallback") then
		tool:Destroy()
	end
	print("[Rig] restored: BETA_Pick=" .. tostring(testPlayer:GetAttribute("BETA_Pick"))
		.. ", " .. tostring(hiddenCount) .. " world seam(s) were hidden and are back")
end

-- ================================================================ the client phase
-- One client path for input means a ContextActionService binding plus a touch overlay, not Activated alone.
local function runClient()
	local player = Players.LocalPlayer
	local plrGui = player:FindFirstChild("PlayerGui")

	local info = ContextActionService:GetAllBoundActionInfo()
	local bound = {}
	for name in pairs(info) do
		table.insert(bound, name)
	end
	table.sort(bound)
	local swingName, touchName
	for _, name in ipairs(bound) do
		local lower = string.lower(name)
		if lower:find("swing") or lower:find("mine") or lower:find("pick") then
			swingName = swingName or name
		end
	end

	local overlay
	if plrGui then
		for _, gui in ipairs(plrGui:GetChildren()) do
			if gui:IsA("ScreenGui") then
				for _, d in ipairs(gui:GetDescendants()) do
					if (d:IsA("TextButton") or d:IsA("ImageButton"))
						and (string.lower(d.Name):find("swing") or string.lower(d.Name):find("mine")) then
						overlay = d
						touchName = gui.Name .. "." .. d.Name
						break
					end
				end
			end
			if overlay then
				break
			end
		end
	end

	report(swingName ~= nil and overlay ~= nil, "4 tap path",
		string.format("ContextActionService binding = %s, touch overlay = %s, all bindings: %s",
			tostring(swingName), tostring(touchName), table.concat(bound, ",")))
end

if MODE == "Client" then
	runClient()
else
	runServer()
end

local pass, fail = 0, 0
for _, line in ipairs(results) do
	if line:sub(1, 4) == "PASS" then
		pass += 1
	else
		fail += 1
	end
end
local summary = string.format("[Rig] %s phase summary: %d pass, %d fail", MODE, pass, fail)
print(summary)
table.insert(results, summary)
return table.concat(results, "\n")
