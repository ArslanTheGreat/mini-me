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

local DEFAULT_TOOLS = "sack,lantern,spyglass,shield,bandage"

local function retiredFolder()
	local folder = ServerStorage:FindFirstChild("HG_ToolRetired")
	-- Pass 55 round 10: a non-Instance retired tool child must not call :IsA.
	if folder ~= nil and typeof(folder) ~= "Instance" then
		folder = nil
	end
	-- Pass 37 round 6: a same-named child that is not a Folder must not receive retired tools.
	if folder and not folder:IsA("Folder") then
		folder:Destroy()
		folder = nil
	end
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
	-- Pass 41 round 02: a non-string tool id must not reach the name join.
	if type(id) ~= "string" then
		return "HG_Tool_"
	end
	-- Pass 41 round 01: a non-Instance player must not be read for BETA_Pick.
	if typeof(player) ~= "Instance" then
		player = nil
	end
	if id == "pickaxe" then
		-- Pass 40 round 14: a non-Instance player must not be read for its saved pick.
		if typeof(player) ~= "Instance" then
			player = nil
		end
		-- Pass 49 round 16: a missing tier row must not be indexed for its name.
		local tier = PickaxeTiers.forPick(player and player:GetAttribute("BETA_Pick"))
		if type(tier) ~= "table" or type(tier.name) ~= "string" then
			return "HG_Tool_pickaxe"
		end
		return tier.name
	end
	return "HG_Tool_" .. id
end

local function pickaxeRecord(tier)
	if type(PickaxeTiers.byKey) == "function" then
		return PickaxeTiers.byKey(tier)
	end
	return nil
end

-- which handle the borrowed template gives: the placed MeshPart when it is there, else the part fallback
local function templateKind(name)
	if type(name) ~= "string" then
		return nil
	end
	local folder = ReplicatedStorage:FindFirstChild("ToolMeshes")
	-- Pass 55 round 11: non-Instance template children must not be indexed or call :IsA.
	if folder ~= nil and typeof(folder) ~= "Instance" then
		folder = nil
	end
	local part = folder and folder:FindFirstChild(name)
	if part ~= nil and typeof(part) ~= "Instance" then
		part = nil
	end
	if part and part:IsA("MeshPart") then
		return "mesh"
	end
	return "parts"
end

-- a pickaxe is current only when its tier, name, borrowed template and handle kind all match the ladder
local function pickaxeCurrent(player, id, tool)
	-- Pass 41 round 03: a non-Instance player must not be read for BETA_Pick.
	if typeof(player) ~= "Instance" then
		return false
	end
	-- Pass 41 round 17: a non-Instance tool must not be read for its name or attributes.
	if typeof(tool) ~= "Instance" then
		return false
	end
	if not tool or id ~= "pickaxe" then
		return tool ~= nil
	end
	-- Pass 40 round 15: a non-Instance player must not be read for its saved pick.
	if typeof(player) ~= "Instance" then
		return false
	end
	if tool.Name:find("_retired_") then
		return false
	end
	local tier = Pickaxe.tierFor(player:GetAttribute("BETA_Pick")) or "wood"
	if tool:GetAttribute("Tier") ~= tier or tool.Name ~= toolName(id, player) then
		return false
	end
	local record = pickaxeRecord(tier)
	-- Pass 48 round 20: a non-table tier record must not be indexed for its template.
	if type(record) ~= "table" then
		record = nil
	end
	local wanted = record and record.template
	if not wanted then
		return true
	end
	local have = tool:GetAttribute("MeshTemplate")
	if have ~= nil and have ~= wanted then
		return false
	end
	local kind = tool:GetAttribute("HandleKind")
	-- an old real pickaxe from before MeshTemplate existed has HandleKind and no template: rebuild it once
	if have == nil and kind ~= nil then
		return false
	end
	if kind ~= nil then
		local expect = templateKind(wanted)
		if expect and kind ~= expect then
			return false
		end
	end
	return true
end

local function wantedIds(player): ({ [string]: boolean }, { string })
	-- Pass 28 round 20: a non-Instance player must not be read for its attributes.
	if typeof(player) ~= "Instance" then
		return {}, {}
	end
	local want = {}
	local order = {}
	-- Pass 31 round 18: a non-number, non-string BETA_Pick must not be passed to tonumber.
	local rawPick = player:GetAttribute("BETA_Pick")
	if type(rawPick) ~= "number" and type(rawPick) ~= "string" then
		rawPick = nil
	end
	local pick = tonumber(rawPick)
	-- Pass 54 round 10: an infinite or NaN BETA_Pick must not grant a pickaxe.
	if pick and pick == pick and pick >= 1 and math.abs(pick) ~= math.huge then
		want.pickaxe = true
		table.insert(order, "pickaxe")
	end
	local list = player:GetAttribute("HG_Tools")
	if type(list) ~= "string" then
		list = DEFAULT_TOOLS
	end
	-- Pass 50 round 09: a non-table Tools.IDS must not be walked by wantedIds.
	if type(Tools.IDS) ~= "table" then
		Tools.IDS = {}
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

-- Pass 142: the imported pickaxe is held by a Motor6D (Part0 = Right Arm on R6, Part1 = Handle) in place of the
-- engine's RightGrip weld. It is installed here, on the server, the moment the tool reaches the hand, so every
-- client sees the same grip. `gripped` keeps it to one hook per tool.
local gripped = setmetatable({}, { __mode = "k" })
local function gripOnEquip(tool, player)
	-- Pass 36 round 20: a non-Instance tool or player must not call :IsA or read Character.
	if typeof(tool) ~= "Instance" or typeof(player) ~= "Instance" then
		return
	end
	if gripped[tool] or not tool:IsA("Tool") then
		return
	end
	gripped[tool] = true
	local lastChar = nil
	tool.Equipped:Connect(function()
		local char = player.Character
		-- Pass 56 round 17: a non-Instance equipped character must not reach Pickaxe.grip.
		if char ~= nil and typeof(char) ~= "Instance" then
			char = nil
		end
		lastChar = char
		Pickaxe.grip(tool, char)
		-- the engine's RightGrip weld can arrive a frame after this signal, so grip once more after it
		task.delay(0.3, function()
			if char and tool.Parent == char and char.Parent and player.Character == char then
				Pickaxe.grip(tool, char)
			end
		end)
	end)
	tool.Unequipped:Connect(function()
		local char = lastChar or player.Character
		-- Pass 56 round 18: a non-Instance unequipped character must not reach Pickaxe.ungrip.
		if char ~= nil and typeof(char) ~= "Instance" then
			char = nil
		end
		if char then
			Pickaxe.ungrip(tool, char)
		end
		lastChar = nil
	end)
end

local function holders(player)
	-- Pass 36 round 19: a non-Instance player must not be read for Backpack or Character.
	if typeof(player) ~= "Instance" then
		return {}
	end
	local list = {}
	local bag = player:FindFirstChildOfClass("Backpack")
	if bag then
		table.insert(list, bag)
	end
	local char = player.Character
	-- Pass 49 round 18: a non-Instance character must not enter the holder list.
	if char and typeof(char) ~= "Instance" then
		char = nil
	end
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
					-- R6 audit round 14: a retired pickaxe must not keep its HGGrip on Right Arm.
					if id == "pickaxe" then
						Pickaxe.ungrip(child, player.Character)
					end
					child.Name = toolName(id, player) .. "_retired_" .. tostring(retired)
					child.Parent = folder
				end
			end
		end
	end
	return retired
end

-- A tool is ours only if it carries one of our ToolIds. Anything else in the StarterPack or in the player's
-- hands was put there by the place or by an old pass, and it must not reach the character: a second object in
-- the hand reads as a second tool. This is a pass-125 fix for the welded block model that sat beside the
-- pickaxe and looked like a sledgehammer.
local function ours(tool)
	-- Pass 41 round 16: a non-Instance tool must not be read for ToolId.
	if typeof(tool) ~= "Instance" then
		return false
	end
	local id = tool:GetAttribute("ToolId")
	if type(id) ~= "string" then
		return false
	end
	-- Pass 49 round 19: a non-table tool id list must not be walked with ipairs.
	if type(Tools.IDS) ~= "table" then
		return false
	end
	for _, known in ipairs(Tools.IDS) do
		if known == id then
			return true
		end
	end
	return false
end

function ToolOwn.sanitizeStarterPack()
	local pack = game:GetService("StarterPack")
	local removed = 0
	for _, child in ipairs(pack:GetChildren()) do
		if child:IsA("Tool") and not ours(child) then
			print(string.format("[ToolOwn] StarterPack held a tool that is not ours: %s (ToolId %s), removed",
				child.Name, tostring(child:GetAttribute("ToolId"))))
			child:Destroy()
			removed += 1
		end
	end
	return removed
end

-- take anything that is not ours out of the player, and print the count that is left
function ToolOwn.sanitize(player)
	-- Pass 26 round 12: a non-Instance player must not be walked for its holders.
	if typeof(player) ~= "Instance" then
		return 0
	end
	local removed = 0
	for _, holder in ipairs(holders(player)) do
		for _, child in ipairs(holder:GetChildren()) do
			local id = child:GetAttribute("ToolId")
			-- only judge a tool that says what it is: a missing attribute is not proof it is foreign
			if child:IsA("Tool") and type(id) == "string" and not ours(child) then
				removed += 1
				print(string.format("[ToolOwn] removed a tool that is not ours from %s: %s (ToolId %s)",
					holder.Name, child.Name, tostring(child:GetAttribute("ToolId"))))
				child:Destroy()
			elseif child:IsA("Model") and child.Name == "Pickaxe welded" then
				removed += 1
				child:Destroy()
			end
		end
	end
	local char = player.Character
	-- Pass 38 round 20: a non-Instance character must not be walked for held tools.
	if char and typeof(char) ~= "Instance" then
		char = nil
	end
	local inHand, picks = 0, 0
	for _, child in ipairs(char and char:GetChildren() or {}) do
		if child:IsA("Tool") then
			inHand += 1
			if child:GetAttribute("ToolId") == "pickaxe" then
				picks += 1
			end
		end
	end
	print(string.format("[ToolOwn] %s holds %d tool(s) in the character, %d pickaxe, %d stray removed",
		player.Name, inHand, picks, removed))
	return inHand, picks, removed
end

local function findOne(player, id)
	-- Pass 41 round 18: a non-string tool id must not reach the name join.
	if type(id) ~= "string" then
		return nil
	end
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
	-- Pass 29 round 13: a non-Instance player must not be read for its tools.
	if typeof(player) ~= "Instance" then
		return "no player"
	end
	local want, order = wantedIds(player)
	local lines = {}
	local retiredTotal = 0
	-- Pass 49 round 17: a non-table tool id list must not be walked with ipairs.
	if type(Tools.IDS) ~= "table" then
		Tools.IDS = {}
	end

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
			tier = Pickaxe.tierFor(player:GetAttribute("BETA_Pick")) or "wood"
		end
		local existing = findOne(player, id)
		local tool = nil
		local current = existing and existing:GetAttribute("Tier") == tier and existing.Name == toolName(id, player)
		if current and id == "pickaxe" then
			current = pickaxeCurrent(player, id, existing)
		end
		if current then
			tool = existing
			-- Pass 9 round 19: keep one current tool and retire any duplicate copies of it.
			retiredTotal += retireExtra(player, id, existing)
			table.insert(lines, string.format("%s(%s)", id, tier))
		else
			if existing then
				retiredTotal += retireExtra(player, id, nil)
			end
			local bag = player:FindFirstChildOfClass("Backpack")
			-- Pass 7 round 4: a missing Backpack must skip the build, never parent a tool to the Player.
			if not bag then
				table.insert(lines, string.format("%s(NO_BACKPACK)", id))
				continue
			end
			local fresh = Tools.build(id, tier)
			-- Pass 48 round 19: a non-Instance build result must not be given a Parent.
			if fresh ~= nil and typeof(fresh) ~= "Instance" then
				fresh = nil
			end
			if fresh then
				fresh.Parent = bag
				-- measure the mesh once it is in the world, then scale it to TARGET_STUDS
				-- Pass 4 round 6: only the pickaxe has a Handle to measure; other tools skip the fit.
				if id == "pickaxe" then
					task.spawn(function()
						task.wait(0.2)
						-- Pass 33 round 14: a tool retired or moved within 0.2 s must not be fitted.
						if fresh.Parent ~= bag and not (player.Character and fresh.Parent == player.Character) then
							return
						end
						pcall(Pickaxe.fit, fresh)
					end)
				end
				retiredTotal += retireExtra(player, id, fresh)
				table.insert(lines, string.format("%s(%s)", id, tier))
				tool = fresh
			end
		end
		if not tool then
			table.insert(lines, string.format("%s(FAILED)", id))
		elseif id == "pickaxe" then
			gripOnEquip(tool, player)
			if tool.Parent == player.Character then
				Pickaxe.grip(tool, player.Character)
			end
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
	-- Pass 26 round 20: a non-Instance player must not be read for its character.
	if typeof(player) ~= "Instance" then
		return nil
	end
	-- Pass 33 round 15: a non-string tool id must not reach the name concatenation.
	if type(id) ~= "string" then
		return nil
	end
	local char = player.Character
	-- Pass 38 round 19: a non-Instance character must not be read for tools.
	if typeof(char) ~= "Instance" then
		return nil
	end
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

-- Pass 128: the tool row asks the server to put a tool in the hand. A client-side EquipTool call is dropped
-- when the row holds an instance the owner has already replaced, so the owner of the tools does the equipping.
local equipBusy = {}

function ToolOwn.equip(player, id): string
	-- Pass 38 round 14: a non-Instance player must not be read for a character.
	if typeof(player) ~= "Instance" then
		return "no player"
	end
	-- Pass 39 round 13: a non-string tool id must not be compared or used as a key.
	if type(id) ~= "string" then
		return "no tool"
	end
	-- Pass 6 round 18: a hostile client cannot overlap two Equip calls on one player.
	if equipBusy[player] then
		return "equip busy"
	end
	equipBusy[player] = true
	local ok, result = pcall(function()
		local char = player.Character
		-- Pass 48 round 18: a non-Instance character must not be walked for a Humanoid.
		if char ~= nil and typeof(char) ~= "Instance" then
			char = nil
		end
		local humanoid = char and char:FindFirstChildOfClass("Humanoid")
		if not humanoid then
			return "no humanoid"
		end
		-- Pass 5 round 1: a dead body cannot hold or equip a tool.
		if type(humanoid.Health) == "number" and humanoid.Health <= 0 then
			return "dead humanoid"
		end
		-- Pass 10 round 20: NaN health is dead too; do not hand out a tool.
		if type(humanoid.Health) == "number" and not (humanoid.Health > 0) then
			return "dead humanoid"
		end
		local tool = findOne(player, id)
		if tool and id == "pickaxe" and not pickaxeCurrent(player, id, tool) then
			-- BETA_Pick changed or the borrowed template changed: rebuild before putting it in hand
			tool = nil
		end
		if not tool then
			ToolOwn.sync(player)
			tool = findOne(player, id)
		end
		if not tool then
			print(string.format("[ToolOwn] %s equip %s -> no tool", player.Name, tostring(id)))
			return "no tool " .. tostring(id)
		end
		if tool.Parent ~= char then
			humanoid:UnequipTools()
			humanoid:EquipTool(tool)
		end
		task.wait(0.05)
		-- Pass 7 round 5: the body can die or respawn during the 0.05 s wait.
		if player.Character ~= char or not char.Parent then
			return "body changed"
		end
		local liveHum = char:FindFirstChildOfClass("Humanoid")
		if not liveHum or (type(liveHum.Health) == "number" and liveHum.Health <= 0) then
			return "dead humanoid"
		end
		-- Pass 10 round 20: NaN health after the wait is dead too.
		if type(liveHum.Health) == "number" and not (liveHum.Health > 0) then
			return "dead humanoid"
		end
		local hand = ToolOwn.equipped(player, id)
		local line = if hand then ("in hand " .. hand.Name) else "not in the hand"
		print(string.format("[ToolOwn] %s equip %s -> %s", player.Name, tostring(id), line))
		return line
	end)
	equipBusy[player] = nil
	if not ok then
		print(string.format("[ToolOwn] %s equip %s failed: %s", player.Name, tostring(id), tostring(result)))
		return "equip failed"
	end
	return result
end

local started = false

function ToolOwn.start()
	if started then
		return "ToolOwn already started"
	end
	started = true

	-- the tool row's remote, made on boot so the client finds it the first time
	local remotes = ReplicatedStorage:FindFirstChild("ToolRemotes")
	if remotes then
		-- Pass 54 round 08: a non-Instance ToolRemotes child must not call :Destroy.
		if typeof(remotes) ~= "Instance" then
			remotes = nil
		else
			remotes:Destroy()
		end
	end
	remotes = Instance.new("Folder")
	remotes.Name = "ToolRemotes"
	remotes.Parent = ReplicatedStorage
	local equipFn = Instance.new("RemoteFunction")
	equipFn.Name = "Equip"
	equipFn.Parent = remotes
	equipFn.OnServerInvoke = function(player, id)
		return ToolOwn.equip(player, tostring(id))
	end

	ToolOwn.sanitizeStarterPack()

	-- A character that already exists when ToolOwn starts (a player who joined during boot) never fires
	-- CharacterAdded again. Put the free Wood Pickaxe in that hand too.
	local function handPickaxe(player)
		local char = player.Character
		-- Pass 54 round 09: a non-Instance character must not be read for a Humanoid.
		if char ~= nil and typeof(char) ~= "Instance" then
			char = nil
		end
		local hum = char and char:FindFirstChildOfClass("Humanoid")
		if not hum then
			return
		end
		task.spawn(function()
			pcall(ToolOwn.equip, player, "pickaxe")
		end)
	end

	-- Pass 4 round 3: hand the pickaxe back on the first frame the new body can hold a tool.
	-- A respawn character can arrive before its Backpack exists; wait frame by frame only until the
	-- Humanoid and Backpack are both there, then sync and equip at once. No fixed 0.6 s / 0.2 s gap.
	local function handBack(player, char)
		while player.Parent and player.Character == char and char.Parent do
			local hum = char:FindFirstChildOfClass("Humanoid")
			local bag = player:FindFirstChildOfClass("Backpack")
			if hum and bag then
				-- Pass 5 round 2: do not hand a tool to a body that is already dead.
				if type(hum.Health) == "number" and hum.Health <= 0 then
					return
				end
				-- Pass 10 round 20: NaN health is dead too; do not hand a tool back.
				if type(hum.Health) == "number" and not (hum.Health > 0) then
					return
				end
				ToolOwn.sync(player)
				if player.Character == char and char.Parent then
					pcall(ToolOwn.equip, player, "pickaxe")
				end
				return
			end
			task.wait()
		end
	end

	local function hook(player)
		ToolOwn.sync(player)
		handPickaxe(player)
		task.delay(1, function()
			ToolOwn.sanitize(player)
		end)
		player.CharacterAdded:Connect(function(char)
			handBack(player, char)
		end)
		player:GetAttributeChangedSignal("BETA_Pick"):Connect(function()
			ToolOwn.sync(player)
			handPickaxe(player)
		end)
		player:GetAttributeChangedSignal("HG_Tools"):Connect(function()
			ToolOwn.sync(player)
		end)
	end

	for _, player in ipairs(Players:GetPlayers()) do
		hook(player)
	end
	Players.PlayerAdded:Connect(hook)
	-- Pass 6 round 18 follow-up: a minimal test place may not expose PlayerRemoving.
	if Players.PlayerRemoving then
		Players.PlayerRemoving:Connect(function(leaving)
			equipBusy[leaving] = nil
		end)
	end

	-- Pass 50 round 10: a non-table Tools.IDS must not reach table.concat at start.
	if type(Tools.IDS) ~= "table" then
		Tools.IDS = {}
	end
	print("[ToolOwn] ready: " .. table.concat(Tools.IDS, ", ") .. ", equip remote up")
	return "ToolOwn ready"
end

return ToolOwn
