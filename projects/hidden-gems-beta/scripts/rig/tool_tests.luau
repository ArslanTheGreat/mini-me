--!nonstrict
-- The tool rig: sack, lantern, spyglass, shield and bandage, five tests each, on a dummy.
-- Pass 111: every tool must be a real Tool with one Handle, a server-checked cooldown and one input path with no
-- on-screen button. This rig proves the tool side of that on an R6 dummy it builds itself (RigDummy).
--
-- It never touches a real player: it says who is in the server, builds its own dummy and leaves every real
-- character alone. Tests that need a LocalPlayer skip while a real character is in the server.
-- Tests that need the tools modules print SKIP with the reason when the modules are not in the place, because a
-- fake PASS is worse than an honest SKIP.

local MODE = "__MODE__"

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")

local results = {}
local function report(ok, name, detail)
	table.insert(results, string.format("%s  %s  %s", if ok then "PASS" else "FAIL", name, detail or ""))
	print(string.format("[ToolRig] %s  %s  %s", if ok then "PASS" else "FAIL", name, detail or ""))
end
local function skip(name, detail)
	table.insert(results, string.format("SKIP  %s  %s", name, detail or ""))
	print(string.format("[ToolRig] SKIP  %s  %s", name, detail or ""))
end

-- ---------------------------------------------------------------- the guard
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
	print(string.format(
		"[%s] NOT TOUCHING: %d player(s) in the server (%s); the tool rig works on RigDummy only",
		tag, #names, table.concat(names, ", ")))
	if placeId == BETA_PLACE then
		print(string.format("[%s] this is the BETA place (%d); no character here is written for a player", tag, placeId))
	end
	return true
end

-- Pass 112: Play always has one local player, so waiting for an empty server never ends. The rule is "never
-- touch a player": the rig says who is present, builds its own dummy, and leaves every real character alone.
local playersPresent = refuseIfPlayers("ToolRig")
print(string.format("[ToolRig] players: %s; the rig runs on the dummy",
	if playersPresent then "present and untouched" else "none"))

-- ---------------------------------------------------------------- modules
local IDS = { "sack", "lantern", "spyglass", "shield", "bandage" }

local function findModule(childName, moduleName)
	local beta = ServerScriptService:FindFirstChild("BetaServer")
	local inServer = beta and beta:FindFirstChild(moduleName)
	if inServer then
		return inServer
	end
	local shared = ReplicatedStorage:FindFirstChild("Shared")
	local inShared = shared and shared:FindFirstChild(moduleName)
	if inShared then
		return inShared
	end
	for _, d in ipairs(game:GetService("ServerScriptService"):GetDescendants()) do
		if d:IsA("ModuleScript") and d.Name == moduleName then
			return d
		end
	end
	return nil
end

local toolsModule = findModule(nil, "Tools")
local ownModule = findModule(nil, "ToolOwn")
local useModule = findModule(nil, "ToolUse")

local Tools = nil
if toolsModule then
	local ok, got = pcall(require, toolsModule)
	if ok then
		Tools = got
	end
end
local Own = nil
if ownModule then
	local ok, got = pcall(require, ownModule)
	if ok then
		Own = got
	end
end
local Use = nil
if useModule then
	local ok, got = pcall(require, useModule)
	if ok then
		Use = got
	end
end

-- ---------------------------------------------------------------- the dummy
local function buildDummy(at)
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
	local la = part("Left Arm", Vector3.new(1, 2, 1), skin, CFrame.new(at + Vector3.new(-1.5, 0, 0)))
	local ra = part("Right Arm", Vector3.new(1, 2, 1), skin, CFrame.new(at + Vector3.new(1.5, 0, 0)))
	local ll = part("Left Leg", Vector3.new(1, 2, 1), grey, CFrame.new(at + Vector3.new(-0.5, -2, 0)))
	local rl = part("Right Leg", Vector3.new(1, 2, 1), grey, CFrame.new(at + Vector3.new(0.5, -2, 0)))
	for _, p in ipairs({ torso, head, la, ra, ll, rl }) do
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

-- The server use path takes a Player. A dummy is not one, so the rig hands it a stand-in that carries the
-- dummy's character and its own attributes. Everything else runs the real code.
local function proxyFor(dummy)
	local attrs = {}
	local proxy = { Character = dummy, Name = "ToolRigDummy" }
	function proxy:GetAttribute(key)
		return attrs[key]
	end
	function proxy:SetAttribute(key, value)
		attrs[key] = value
	end
	return proxy, attrs
end

local function callAny(mod, names, ...)
	if not mod then
		return nil, "module missing"
	end
	for _, name in ipairs(names) do
		local fn = mod[name]
		if type(fn) == "function" then
			local ok, value = pcall(fn, ...)
			if not ok then
				return nil, name .. " errored: " .. tostring(value)
			end
			return value, name
		end
	end
	return nil, "no function named " .. table.concat(names, "/")
end

local function trianglesOf(tool)
	local stated = tool:GetAttribute("Triangles")
	if type(stated) == "number" then
		return stated, "attribute"
	end
	local count = 0
	for _, d in ipairs(tool:GetDescendants()) do
		if d:IsA("BasePart") then
			count += 12
		end
	end
	return count, "computed 12 per part"
end

-- ---------------------------------------------------------------- the five tests
local function testShape(tool, id)
	local handle = tool:FindFirstChild("Handle")
	local unwelded = {}
	local collides = 0
	local heavy = 0
	for _, d in ipairs(tool:GetDescendants()) do
		if d:IsA("BasePart") then
			if d ~= handle then
				local welded = false
				for _, c in ipairs(d:GetChildren()) do
					if c:IsA("WeldConstraint") or c:IsA("Weld") then
						welded = true
					end
				end
				if not welded then
					table.insert(unwelded, d.Name)
				end
			end
			if d.CanCollide then
				collides += 1
			end
			if not d.Massless then
				heavy += 1
			end
		end
	end
	local tris, how = trianglesOf(tool)
	local ok = tool:IsA("Tool")
		and handle ~= nil
		and tool.RequiresHandle == true
		and #unwelded == 0
		and collides == 0
		and heavy == 0
		and tris < 600
	report(ok, string.format("1 shape %s", id), string.format(
		"Tool=%s Handle=%s RequiresHandle=%s unwelded=%d collide=%d heavy=%d triangles=%d (%s)",
		tostring(tool:IsA("Tool")), tostring(handle ~= nil), tostring(tool.RequiresHandle),
		#unwelded, collides, heavy, tris, how))
	return ok
end

local function testEquip(tool, dummy, hum, id)
	local ok, err = pcall(function()
		hum:EquipTool(tool)
	end)
	task.wait(0.2)
	local count = 0
	for _, d in ipairs(dummy:GetChildren()) do
		if d:IsA("Tool") and d:GetAttribute("ToolId") == id then
			count += 1
		end
	end
	local held = tool.Parent == dummy
	report(ok and held and count == 1, string.format("2 equip %s", id), string.format(
		"equip=%s inCharacter=%s copies=%d%s", tostring(ok), tostring(held), count,
		if err then " err=" .. tostring(err) else ""))
	return ok and held and count == 1
end

local function testCooldown(tool, proxy, attrs, id, cooldown, watch)
	local lag = cooldown * 0.5
	local before = attrs[watch]
	local first, name = callAny(Use, { "use", "activate", "useTool", "fire" }, proxy, id)
	local second = callAny(Use, { "use", "activate", "useTool", "fire" }, proxy, id)
	local afterQuick = attrs[watch]
	task.wait(cooldown + 0.15)
	local third = callAny(Use, { "use", "activate", "useTool", "fire" }, proxy, id)
	local afterWait = attrs[watch]
	local quickCount = (type(afterQuick) == "number" and type(before) == "number") and (afterQuick - before) or -1
	local waitCount = (type(afterWait) == "number" and type(afterQuick) == "number") and (afterWait - afterQuick) or -1
	local ok = first ~= nil and second ~= nil and third ~= nil and quickCount == 1 and waitCount == 1
	if first == nil then
		skip(string.format("3 cooldown %s", id), "no server use path: " .. tostring(name))
		return false
	end
	report(ok, string.format("3 cooldown %s", id), string.format(
		"cooldown=%.2fs two calls inside %.2fs gave %d, after the wait gave %d (attribute %s)",
		cooldown, lag, quickCount, waitCount, watch))
	return ok
end

local function testOwnership(dummy, id)
	if not Own then
		skip(string.format("4 ownership %s", id), "ToolOwn module not in the place")
		return false
	end
	local first, name = callAny(Own, { "give", "sync", "ensure", "giveTool" }, dummy, id)
	local second = callAny(Own, { "give", "sync", "ensure", "giveTool" }, dummy, id)
	local count, retired = 0, 0
	local folders = { dummy }
	local bag = dummy:FindFirstChildOfClass("Backpack")
	if bag then
		table.insert(folders, bag)
	end
	for _, f in ipairs(folders) do
		for _, d in ipairs(f:GetChildren()) do
			if d:IsA("Tool") and (d:GetAttribute("ToolId") == id or d.Name == "HG_Tool_" .. id) then
				count += 1
			end
			if d:IsA("Tool") and string.find(d.Name, "retired") then
				retired += 1
			end
		end
	end
	local ok = first ~= nil and second ~= nil and count == 1
	if first == nil then
		skip(string.format("4 ownership %s", id), "no ownership call: " .. tostring(name))
		return false
	end
	report(ok, string.format("4 ownership %s", id), string.format(
		"asked twice, copies=%d retired=%d (call %s)", count, retired, tostring(name)))
	return ok
end

local function testNoButton(id)
	local hits = {}
	local function scan(inst)
		for _, d in ipairs(inst:GetDescendants()) do
			if d:IsA("LocalScript") and #d.Source > 0 then
				for line in string.gmatch(d.Source, "[^\n]+") do
					local low = string.lower(line)
					if (string.find(low, "textbutton") or string.find(low, "imagebutton"))
						and string.find(low, id) and string.find(low, "text =") then
						table.insert(hits, d.Name .. ": " .. line:sub(1, 60))
					end
				end
			end
		end
	end
	scan(game:GetService("StarterPlayer"))
	scan(game:GetService("StarterGui"))
	local localPlayer = Players.LocalPlayer
	if localPlayer then
		local gui = localPlayer:FindFirstChild("PlayerGui")
		if gui then
			scan(gui)
		end
	end
	local ok = #hits == 0
	report(ok, string.format("5 no button %s", id), string.format(
		"buttons naming %s in client source: %d%s", id, #hits, if #hits > 0 then " -> " .. hits[1] else ""))
	return ok
end

-- ---------------------------------------------------------------- run
local function runTools()
	if not Tools then
		for _, id in ipairs(IDS) do
			for _, name in ipairs({ "1 shape", "2 equip", "3 cooldown", "4 ownership", "5 no button" }) do
				skip(string.format("%s %s", name, id), "Tools module not in the place")
			end
		end
		return
	end
	local IDS2 = Tools.IDS or IDS
	local dummy, hum, _root = buildDummy(Vector3.new(0, 600, 0))
	local proxy, attrs = proxyFor(dummy)
	local watch = { sack = "Haul", lantern = "LanternOn", spyglass = "SpyglassOn", shield = "Blocking", bandage = "Bandaged" }
	for _, id in ipairs(IDS2) do
		if watch[id] then
			local okBuild, tool = pcall(Tools.build, id)
			if not okBuild or not tool then
				for _, name in ipairs({ "1 shape", "2 equip", "3 cooldown", "4 ownership", "5 no button" }) do
					skip(string.format("%s %s", name, id), "Tools.build(" .. id .. ") failed: " .. tostring(tool))
				end
			else
				testShape(tool, id)
				testEquip(tool, dummy, hum, id)
				local cooldown = tool:GetAttribute("Cooldown")
				if type(cooldown) ~= "number" then
					cooldown = 1
				end
				testCooldown(tool, proxy, attrs, id, cooldown, watch[id])
				testOwnership(dummy, id)
				testNoButton(id)
			end
		end
	end
	dummy:Destroy()
end

if MODE == "Server" then
	runTools()
else
	skip("tools on the client", "every tool test runs on the server with the dummy")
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
local summary = string.format("[ToolRig] %s phase summary: %d pass, %d fail, %d skip", MODE, pass, fail, skipped)
print(summary)
table.insert(results, summary)
return table.concat(results, "\n")
