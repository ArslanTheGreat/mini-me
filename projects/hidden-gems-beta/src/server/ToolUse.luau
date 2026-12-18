--!nonstrict
-- ServerScriptService/BetaServer/ToolUse
-- Pass 111: one server guard for every tool use. The client sends only the tool id; the server decides.
--
-- Validation order, and it stops at the first failure:
--   1. the id is one of Tools.IDS
--   2. the player has that tool equipped right now (a tool in the Backpack is not in the hand)
--   3. the tool's own ToolId attribute matches the id the client sent
--   4. the cooldown from the tool's Cooldown attribute has passed for this player and this id
--   5. the pickaxe alone: the target seam must be inside the tool's Reach and inside the swing arc, which
--      PhysicalMining.strike already enforces; every other tool works at arm's length
--
-- On success each tool does its small job for the sending player only. Nothing here reads or writes another
-- player's character, root, walk speed or Backpack.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Tools = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Tools"))
local ToolOwn = require(script.Parent:WaitForChild("ToolOwn"))

local ToolUse = {}

local REMOTE_FOLDER = "HG_ToolRemotes"
local REMOTE_NAME = "HG_ToolUse"

local lastUse = {} -- [player] = { [id] = os.clock() }

local function known(id)
	-- Pass 42 round 17: a non-table Tools.IDS must not be walked with ipairs.
	if type(Tools.IDS) ~= "table" then
		return false
	end
	for _, knownId in ipairs(Tools.IDS) do
		if knownId == id then
			return true
		end
	end
	return false
end

local useTokens = {} -- [player] = { [name] = token }

local function setFor(player, name, seconds)
	-- Pass 42 round 18: a non-Instance player must not be written.
	if typeof(player) ~= "Instance" then
		return
	end
	-- Pass 46 round 18: a non-string attribute name or non-finite delay must not reach SetAttribute or task.delay.
	if type(name) ~= "string" or name == "" then
		return
	end
	if type(seconds) ~= "number" or seconds ~= seconds or math.abs(seconds) == math.huge or seconds < 0 then
		seconds = 0
	end
	-- Pass 7 round 16: a token per player and tool name, so an old delayed clear cannot turn off a
	-- newer use of the same tool early.
	local byName = useTokens[player]
	-- Pass 44 round 13: a non-table token map must be replaced before indexing.
	if type(byName) ~= "table" then
		byName = {}
		useTokens[player] = byName
	end
	-- Pass 51 round 18: a non-number token map value must not error the increment.
	local previous = byName[name]
	if type(previous) ~= "number" or previous ~= previous or math.abs(previous) == math.huge then
		previous = 0
	end
	local token = previous + 1
	byName[name] = token
	player:SetAttribute(name, true)
	task.delay(seconds, function()
		if player.Parent and useTokens[player] == byName and byName[name] == token then
			player:SetAttribute(name, false)
		end
	end)
end

-- what each tool does, for the sending player only
local JOBS = {
	sack = function(player, _tool)
		-- Pass 30 round 04: a non-number, NaN or infinite Haul must not error or poison the haul.
		local rawHaul = player:GetAttribute("Haul")
		if type(rawHaul) ~= "number" and type(rawHaul) ~= "string" then
			rawHaul = 0
		end
		local haul = tonumber(rawHaul)
		if not haul or haul ~= haul or math.abs(haul) == math.huge or haul < 0 then
			haul = 0
		end
		haul = math.floor(haul)
		player:SetAttribute("Haul", haul + 1)
		print(string.format("[ToolUse] %s sack hauls, Haul now %d", player.Name, player:GetAttribute("Haul")))
		return true
	end,
	lantern = function(player, _tool)
		player:SetAttribute("LanternDim", false)
		setFor(player, "LanternOn", 8)
		print(string.format("[ToolUse] %s lantern lights for 8 s", player.Name))
		return true
	end,
	spyglass = function(player, _tool)
		setFor(player, "SpyglassOn", 6)
		print(string.format("[ToolUse] %s spyglass up for 6 s", player.Name))
		return true
	end,
	shield = function(player, _tool)
		setFor(player, "Blocking", 2)
		print(string.format("[ToolUse] %s shield up for 2 s", player.Name))
		return true
	end,
	bandage = function(player, _tool)
		local char = player.Character
		-- Pass 39 round 11: a non-Instance character must not be walked for a Humanoid.
		if char and typeof(char) ~= "Instance" then
			char = nil
		end
		local hum = char and char:FindFirstChildOfClass("Humanoid")
		-- Pass 56 round 20: a non-Instance Humanoid must not be read for health.
		if hum ~= nil and typeof(hum) ~= "Instance" then
			hum = nil
		end
		if not hum then
			print(string.format("[ToolUse] %s bandage: no Humanoid, nothing healed", player.Name))
			return false
		end
		-- Pass 20 round 3: a non-number, NaN or infinite Health must not error or poison the heal.
		-- Pass 35 round 14: a non-number, non-string Health must not be passed to tonumber.
		if type(hum.Health) ~= "number" and type(hum.Health) ~= "string" then
			print(string.format("[ToolUse] %s bandage: bad health, nothing healed", player.Name))
			return false
		end
		local hp = tonumber(hum.Health)
		if not hp or hp ~= hp or math.abs(hp) == math.huge then
			print(string.format("[ToolUse] %s bandage: bad health, nothing healed", player.Name))
			return false
		end
		if hp <= 0 then
			print(string.format("[ToolUse] %s bandage: already down, nothing healed", player.Name))
			return false
		end
		-- Pass 35 round 15: a non-number, non-string MaxHealth must not be passed to tonumber.
		if type(hum.MaxHealth) ~= "number" and type(hum.MaxHealth) ~= "string" then
			hum.MaxHealth = 100
		end
		local maxHealth = tonumber(hum.MaxHealth)
		if not maxHealth or maxHealth ~= maxHealth or maxHealth <= 0 or math.abs(maxHealth) == math.huge then
			maxHealth = 100
		end
		hum.Health = math.min(maxHealth, hp + 25)
		setFor(player, "Bandaged", 8)
		print(string.format("[ToolUse] %s bandage heals 25, health now %.0f", player.Name, hum.Health))
		return true
	end,
	pickaxe = function(player, _tool)
		local result = false
		local ok, err = pcall(function()
			local PhysicalMining = require(script.Parent:WaitForChild("PhysicalMining"))
			result = PhysicalMining.strike(player, nil) == true
		end)
		if not ok then
			print(string.format("[ToolUse] %s pickaxe strike failed: %s", player.Name, tostring(err)))
			return false
		end
		if not result then
			print(string.format("[ToolUse] %s pickaxe swing did not land", player.Name))
			return false
		end
		print(string.format("[ToolUse] %s pickaxe strike", player.Name))
		return true
	end,
}

local function onUse(player, id)
	-- Pass 40 round 20: a non-Instance player must not be read for its name before any guard.
	if typeof(player) ~= "Instance" then
		return
	end
	if type(id) ~= "string" or not known(id) then
		print(string.format("[ToolUse] %s sent an unknown tool id: %s", player.Name, tostring(id)))
		return
	end
	local tool = ToolOwn.equipped(player, id)
	if not tool then
		print(string.format("[ToolUse] %s used %s but it is not in the hand", player.Name, id))
		return
	end
	if tool:GetAttribute("ToolId") ~= id then
		print(string.format("[ToolUse] %s tool id mismatch: sent %s, tool says %s", player.Name, id, tostring(tool:GetAttribute("ToolId"))))
		return
	end
	-- Pass 4 round 17: a dead or missing Humanoid cannot use a tool.
	local char = player.Character
	-- Pass 39 round 12: a non-Instance character must not be walked for a Humanoid.
	if char and typeof(char) ~= "Instance" then
		char = nil
	end
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	if char and (not hum or (type(hum.Health) == "number" and hum.Health <= 0)) then
		print(string.format("[ToolUse] %s has no living Humanoid, %s refused", player.Name, id))
		return
	end
	-- Pass 10 round 19: NaN health is not a living Humanoid; refuse the tool use.
	if char and hum and type(hum.Health) == "number" and not (hum.Health > 0) then
		print(string.format("[ToolUse] %s has no living Humanoid, %s refused", player.Name, id))
		return
	end
	-- Pass 23 round 9: an infinite Health body is not a living Humanoid either.
	if char and hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then
		print(string.format("[ToolUse] %s has no living Humanoid, %s refused", player.Name, id))
		return
	end
	-- Pass 35 round 13: a non-number, non-string Cooldown attribute must not be passed to tonumber.
	local rawCooldown = tool:GetAttribute("Cooldown")
	if type(rawCooldown) ~= "number" and type(rawCooldown) ~= "string" then
		tool:SetAttribute("Cooldown", 1)
	end
	local gap = tonumber(tool:GetAttribute("Cooldown")) or 1
	-- Pass 7 round 6: a NaN or non-positive Cooldown must not bypass the tool cooldown.
	if type(gap) ~= "number" or not (gap > 0) then
		gap = 1
	end
	-- Pass 10 round 19: an infinite Cooldown must not block the tool for ever.
	if gap == math.huge then
		gap = 1
	end
	local now = os.clock()
	local mine = lastUse[player]
	-- Pass 44 round 14: a non-table cooldown map must be replaced before indexing.
	if type(mine) ~= "table" then
		mine = {}
		lastUse[player] = mine
	end
	if now - (mine[id] or -1) < gap then
		return
	end
	local job = JOBS[id]
	-- Pass 54 round 05: a malformed job entry must not be called.
	if type(job) ~= "function" then
		return
	end
	if job(player, tool) then
		mine[id] = now
	end
end

local started = false

function ToolUse.start()
	-- Pass 3 round 20: a second start must not connect OnServerEvent and PlayerRemoving twice.
	if started then
		return "ToolUse already started"
	end
	local folder = ReplicatedStorage:FindFirstChild(REMOTE_FOLDER)
	-- Pass 55 round 08: a non-Instance remotes folder child must not call :IsA.
	if folder ~= nil and typeof(folder) ~= "Instance" then
		folder = nil
	end
	-- Pass 20 round 1: a same-named child that is not a Folder must not be used as the remotes container.
	if folder and not folder:IsA("Folder") then
		folder:Destroy()
		folder = nil
	end
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = REMOTE_FOLDER
		folder.Parent = ReplicatedStorage
	end
	local remote = folder:FindFirstChild(REMOTE_NAME)
	-- Pass 55 round 09: a non-Instance remotes event child must not call :IsA.
	if remote ~= nil and typeof(remote) ~= "Instance" then
		remote = nil
	end
	-- Pass 20 round 2: a same-named child that is not a RemoteEvent must not reach OnServerEvent.
	if remote and not remote:IsA("RemoteEvent") then
		remote:Destroy()
		remote = nil
	end
	if not remote then
		remote = Instance.new("RemoteEvent")
		remote.Name = REMOTE_NAME
		remote.Parent = folder
	end
	-- Pass 22 round 19: a failed setup must not leave ToolUse marked started with no connection.
	started = true
	remote.OnServerEvent:Connect(onUse)
	-- Pass 54 round 04: a minimal test place may not expose PlayerRemoving.
	if Players.PlayerRemoving then
		Players.PlayerRemoving:Connect(function(player)
			lastUse[player] = nil
			useTokens[player] = nil
		end)
	end
	-- Pass 43 round 7: a non-table Tools.IDS must not reach table.concat.
	local idList = if type(Tools.IDS) == "table" then Tools.IDS else {}
	-- Pass 51 round 19: non-string tool ids must not reach table.concat.
	local cleanIds = {}
	for _, id in ipairs(idList) do
		if type(id) == "string" then
			table.insert(cleanIds, id)
		end
	end
	idList = cleanIds
	print("[ToolUse] ready: " .. REMOTE_FOLDER .. "." .. REMOTE_NAME .. " guards " .. table.concat(idList, ", "))
	return "ToolUse ready"
end

return ToolUse
