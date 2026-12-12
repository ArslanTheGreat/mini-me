--!nonstrict
-- ServerScriptService/BetaServer/ToolOwn
-- Pass 111: one owner for every player tool, so a player never has two of the same thing.
--
-- Before this, PickaxeOwn kept one pickaxe and nothing kept the rest. Now this module owns all six:
--   pickaxe  - granted when BETA_Pick is 1 or more, tier from that number
--   sack, lantern, spyglass, shield, bandage - granted only when listed in the player attribute HG_Tools
--                                            (comma separated; the default is "sack,lantern")
--
-- It never deletes a tool. A duplicate is renamed HG_Tool_<id>_retired_<n> and moved to a retired folder in
-- ServerStorage, so nothing a player can see disappears by accident. It only ever reads and writes the
-- Backpack and Character of the player it is syncing.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")

local Tools = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Tools"))
local Pickaxe = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Pickaxe"))
local PickaxeTiers = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeTiers"))

local ToolOwn = {}

local DEFAULT_TOOLS = "sack,lantern"

local function retiredFolder()
	local folder = ServerStorage:FindFirstChild("HG_ToolRetired")
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "HG_ToolRetired"
		folder.Parent = ServerStorage
	end
	return folder
end

-- the name a tool of this id has when it is correct. The pickaxe carries the display name from the tier
-- table, because that name is what the player reads on screen; identity is the ToolId attribute, not a key.
local function toolName(id, player)
	if id == "pickaxe" then
		return PickaxeTiers.forPick(player and player:GetAttribute("BETA_Pick")).name
	end
	return "HG_Tool_" .. id
end

local function wantedIds(player): ({ [string]: boolean }, { string })
	local want = {}
	local order = {}
	local pick = tonumber(player:GetAttribute("BETA_Pick"))
	if pick and pick >= 1 then
		want.pickaxe = true
		table.insert(order, "pickaxe")
	end
	local list = player:GetAttribute("HG_Tools")
	if type(list) ~= "string" then
		list = DEFAULT_TOOLS
	end
	for id in string.gmatch(list, "[^,%s]+") do
		if id ~= "pickaxe" then
			local known = false
			for _, knownId in ipairs(Tools.IDS) do
				if knownId == id then
					known = true
				end
			end
			if known and not want[id] then
				want[id] = true
				table.insert(order, id)
			end
		end
	end
	return want, order
end

local function holders(player)
	local list = {}
	local bag = player:FindFirstChildOfClass("Backpack")
	if bag then
		table.insert(list, bag)
	end
	local char = player.Character
	if char then
		table.insert(list, char)
	end
	return list
end

-- keep the first, retire the rest. Nothing is destroyed.
local function retireExtra(player, id, keep)
	local retired = 0
	local folder = nil
	for _, holder in ipairs(holders(player)) do
		for _, child in ipairs(holder:GetChildren()) do
			if child ~= keep and child:IsA("Tool") then
				local isMine = child.Name == toolName(id, player)
					or (child:GetAttribute("ToolId") == id)
				if isMine then
					folder = folder or retiredFolder()
					retired += 1
					child.Name = toolName(id, player) .. "_retired_" .. tostring(retired)
					child.Parent = folder
				end
			end
		end
	end
	return retired
end

local function findOne(player, id)
	for _, holder in ipairs(holders(player)) do
		for _, child in ipairs(holder:GetChildren()) do
			if child:IsA("Tool") and (child.Name == toolName(id, player) or child:GetAttribute("ToolId") == id) then
				if not child.Name:find("_retired_") then
					return child, holder
				end
			end
		end
	end
	return nil
end

-- exactly one of each wanted tool, right tier, right place
function ToolOwn.sync(player): string
	local want, order = wantedIds(player)
	local lines = {}
	local retiredTotal = 0

	-- take away anything that is not wanted any more, by retiring it
	for _, id in ipairs(Tools.IDS) do
		if not want[id] then
			local existing = findOne(player, id)
			if existing then
				retiredTotal += retireExtra(player, id, nil)
			end
		end
	end

	for _, id in ipairs(order) do
		local tier = "timber"
		if id == "pickaxe" then
			tier = Pickaxe.tierFor(player:GetAttribute("BETA_Pick")) or "timber"
		end
		local existing, holder = findOne(player, id)
		local tool = nil
		if existing and existing:GetAttribute("Tier") == tier and existing.Name == toolName(id, player) then
			tool = existing
			table.insert(lines, string.format("%s(%s)", id, tier))
		else
			if existing then
				retiredTotal += retireExtra(player, id, nil)
			end
			local fresh = Tools.build(id, tier)
			if fresh then
				fresh.Parent = player:FindFirstChildOfClass("Backpack") or player
				retiredTotal += retireExtra(player, id, fresh)
				table.insert(lines, string.format("%s(%s)", id, tier))
				tool = fresh
			end
		end
		if not tool then
			table.insert(lines, string.format("%s(FAILED)", id))
		end
	end

	local summary = string.format("[ToolOwn] %s tools: %s", player.Name, (#lines > 0 and table.concat(lines, " ") or "none"))
	if retiredTotal > 0 then
		summary = summary .. string.format(", %d retired", retiredTotal)
	end
	print(summary)
	return summary
end

-- the tool a player actually has in hand, for the use remote
function ToolOwn.equipped(player, id)
	local char = player.Character
	if not char then
		return nil
	end
	local tool = char:FindFirstChild(toolName(id, player))
	if tool and tool:IsA("Tool") and not tool.Name:find("_retired_") then
		return tool
	end
	for _, child in ipairs(char:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == id then
			return child
		end
	end
	return nil
end

local started = false

function ToolOwn.start()
	if started then
		return "ToolOwn already started"
	end
	started = true

	local function hook(player)
		ToolOwn.sync(player)
		player.CharacterAdded:Connect(function()
			task.wait(0.6)
			ToolOwn.sync(player)
		end)
		player:GetAttributeChangedSignal("BETA_Pick"):Connect(function()
			ToolOwn.sync(player)
		end)
		player:GetAttributeChangedSignal("HG_Tools"):Connect(function()
			ToolOwn.sync(player)
		end)
	end

	for _, player in ipairs(Players:GetPlayers()) do
		hook(player)
	end
	Players.PlayerAdded:Connect(hook)

	print("[ToolOwn] ready: " .. table.concat(Tools.IDS, ", "))
	return "ToolOwn ready"
end

return ToolOwn
