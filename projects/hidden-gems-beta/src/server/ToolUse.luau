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
	for _, knownId in ipairs(Tools.IDS) do
		if knownId == id then
			return true
		end
	end
	return false
end

local useTokens = {} -- [player] = { [name] = token }

local function setFor(player, name, seconds)
	-- Pass 7 round 16: a token per player and tool name, so an old delayed clear cannot turn off a
	-- newer use of the same tool early.
	local byName = useTokens[player]
	if not byName then
		byName = {}
		useTokens[player] = byName
	end
	local token = (byName[name] or 0) + 1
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
		-- Pass 11 round 17: NaN, infinite or negative Haul must fall back to zero before adding one.
		local raw = tonumber(player:GetAttribute("Haul")) or 0
		if raw ~= raw or raw == math.huge or raw == -math.huge or raw < 0 then
			raw = 0
		end
		local haul = math.floor(raw) + 1
		player:SetAttribute("Haul", haul)
		print(string.format("[ToolUse] %s sack hauls, Haul now %d", player.Name, haul))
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
		local hum = char and char:FindFirstChildOfClass("Humanoid")
		if not hum then
			print(string.format("[ToolUse] %s bandage: no Humanoid, nothing healed", player.Name))
			return false
		end
		local health = tonumber(hum.Health)
		if health == nil or health ~= health or health == math.huge or health == -math.huge then
			print(string.format("[ToolUse] %s bandage: health is not finite, nothing healed", player.Name))
			return false
		end
		if hum.Health <= 0 then
			print(string.format("[ToolUse] %s bandage: already down, nothing healed", player.Name))
			return false
		end
		local maxHealth = tonumber(hum.MaxHealth)
		if maxHealth == nil or maxHealth ~= maxHealth or maxHealth == math.huge or maxHealth == -math.huge or maxHealth <= 0 then
			maxHealth = 100
			hum.MaxHealth = maxHealth
		end
		hum.Health = math.min(hum.MaxHealth, hum.Health + 25)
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
	-- Pass 17 round 8: a non-number or infinite Health body cannot use a tool.
	if char and hum and (type(hum.Health) ~= "number" or hum.Health == math.huge or hum.Health == -math.huge) then
		print(string.format("[ToolUse] %s has no living Humanoid, %s refused", player.Name, id))
		return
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
	if not mine then
		mine = {}
		lastUse[player] = mine
	end
	if now - (mine[id] or -1) < gap then
		return
	end
	local job = JOBS[id]
	if not job then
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
	started = true
	local folder = ReplicatedStorage:FindFirstChild(REMOTE_FOLDER)
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = REMOTE_FOLDER
		folder.Parent = ReplicatedStorage
	end
	local remote = folder:FindFirstChild(REMOTE_NAME)
	if not remote then
		remote = Instance.new("RemoteEvent")
		remote.Name = REMOTE_NAME
		remote.Parent = folder
	end
	remote.OnServerEvent:Connect(onUse)
	Players.PlayerRemoving:Connect(function(player)
		lastUse[player] = nil
		useTokens[player] = nil
	end)
	print("[ToolUse] ready: " .. REMOTE_FOLDER .. "." .. REMOTE_NAME .. " guards " .. table.concat(Tools.IDS, ", "))
	return "ToolUse ready"
end

return ToolUse
