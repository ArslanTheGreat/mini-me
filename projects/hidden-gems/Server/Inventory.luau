-- Equipment inventory. The server owns it: which items a player has, which are equipped,
-- and what an equipped item does. The client only reads this state and asks to equip.
-- Items are generic: any item in Config.equipment.items with a slot works here.

local Players = game:GetService('Players')
local ReplicatedStorage = game:GetService('ReplicatedStorage')
local Shared = ReplicatedStorage:WaitForChild('Shared')
local Config = require(Shared.Config)
local Save = require(script.Parent.Save)
local ItemVisuals = require(script.Parent.ItemVisuals)

local Equipment = Config.equipment

local Inventory = {}

local remotes = ReplicatedStorage:FindFirstChild('BETA_Remotes')
if not remotes then
	remotes = Instance.new('Folder')
	remotes.Name = 'BETA_Remotes'
	remotes.Parent = ReplicatedStorage
end

local function ensure(className, name)
	local found = remotes:FindFirstChild(name)
	if not found then
		found = Instance.new(className)
		found.Name = name
		found.Parent = remotes
	end
	return found
end

local getInventory = ensure('RemoteFunction', 'BETA_GetInventory')
local equipItem = ensure('RemoteEvent', 'BETA_EquipItem')
local inventoryChanged = ensure('RemoteEvent', 'BETA_InventoryChanged')

local function profile(player)
	local p = Save.profile(player)
	p.inventory = p.inventory or {}
	p.equipped = p.equipped or {}
	return p
end

function Inventory.def(itemId)
	if type(itemId) ~= "string" then
		return nil
	end
	return Equipment.items[itemId]
end

function Inventory.owned(player, itemId)
	if typeof(player) ~= "Instance" or type(itemId) ~= "string" then
		return false
	end
	return (profile(player).inventory[itemId] or 0) > 0
end

-- The list the client draws. Only ids, names and slots leave the server.
function Inventory.state(player)
	if typeof(player) ~= "Instance" then
		return { items = {} }
	end
	local p = profile(player)
	local items = {}
	for itemId, count in pairs(p.inventory) do
		local def = Inventory.def(itemId)
		if def and count > 0 then
			table.insert(items, {
				id = itemId,
				name = def.displayName,
				kind = def.kind,
				slot = def.slot,
				blurb = def.blurb,
				tint = def.tint,
				equipped = p.equipped[def.slot] == itemId,
			})
		end
	end
	table.sort(items, function(a, b)
		if a.slot ~= b.slot then
			return a.slot < b.slot
		end
		return a.name < b.name
	end)
	return { items = items }
end

function Inventory.push(player)
	if typeof(player) ~= "Instance" then
		return
	end
	if player.Parent then
		inventoryChanged:FireClient(player, Inventory.state(player))
	end
end

function Inventory.give(player, itemId, count)
	if typeof(player) ~= "Instance" or type(itemId) ~= "string" then
		return false, 'Bad request.'
	end
	if type(count) ~= "number" or count ~= count or count == math.huge or count == -math.huge or count < 1 then
		count = 1
	end
	count = math.floor(count)
	if not Inventory.def(itemId) then
		return false, 'Unknown item.'
	end
	local p = profile(player)
	p.inventory[itemId] = (p.inventory[itemId] or 0) + (count or 1)
	Inventory.push(player)
	return true
end

local VISUALS = { 'BETA_Hoverboard', 'BETA_Pick' }

local function clearVisuals(player)
	local character = player.Character
	if not character then
		return
	end
	for _, name in ipairs(VISUALS) do
		local found = character:FindFirstChild(name)
		if found then
			found:Destroy()
		end
	end
end

-- The hoverboard lifts the rider so the deck can float above the ground. A new humanoid
-- starts at the game's own hip height, so that starting value is kept on the humanoid.
local function setHover(humanoid, lift)
	local base = humanoid:GetAttribute('BETA_BaseHip')
	if base == nil then
		base = humanoid.HipHeight
		humanoid:SetAttribute('BETA_BaseHip', base)
	end
	humanoid.HipHeight = base + lift
end

-- Set the movement the equipped items give. Called on equip and again on every spawn,
-- because a new character starts at the default walk speed.
function Inventory.applyEffects(player)
	if typeof(player) ~= "Instance" then
		return
	end
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass('Humanoid')
	if not humanoid then
		return
	end
	clearVisuals(player)
	local p = profile(player)
	local speed = Config.walkSpeed
	local lift = 0
	local relicId = p.equipped.relic
	if relicId then
		local def = Inventory.def(relicId)
		if def and def.speed then
			speed = def.speed
			lift = Equipment.board.hoverLift
			ItemVisuals.attachBoard(character, relicId)
		end
	end
	local pickId = p.equipped.pick
	if pickId and Inventory.def(pickId) then
		ItemVisuals.attachPick(character, pickId)
	end
	humanoid.WalkSpeed = speed
	setHover(humanoid, lift)
end

function Inventory.equip(player, itemId)
	if typeof(player) ~= "Instance" or type(itemId) ~= "string" then
		return false, 'Bad request.'
	end
	if not Inventory.owned(player, itemId) then
		return false, 'You do not own that.'
	end
	local def = Inventory.def(itemId)
	if not def then
		return false, 'Unknown item.'
	end
	local p = profile(player)
	p.equipped[def.slot] = itemId
	if def.slot == 'pick' then
		p.pick = def.pick or p.pick
	end
	Save.push(player)
	Inventory.applyEffects(player)
	Inventory.push(player)
	return true
end

function Inventory.unequip(player, slot)
	if typeof(player) ~= "Instance" or type(slot) ~= "string" then
		return false
	end
	local p = profile(player)
	if not p.equipped[slot] then
		return false
	end
	p.equipped[slot] = nil
	if slot == 'pick' then
		p.pick = 0
	end
	Save.push(player)
	Inventory.applyEffects(player)
	Inventory.push(player)
	return true
end

function Inventory.toggle(player, itemId)
	if typeof(player) ~= "Instance" or type(itemId) ~= "string" then
		return false, 'Bad request.'
	end
	local def = Inventory.def(itemId)
	if not def then
		return false, 'Unknown item.'
	end
	if profile(player).equipped[def.slot] == itemId then
		return Inventory.unequip(player, def.slot)
	end
	return Inventory.equip(player, itemId)
end

-- Grant the dev loadout from Config.devAllow. Every other player gets nothing.
function Inventory.onPlayerAdded(player)
	if typeof(player) ~= "Instance" then
		return
	end
	local p = profile(player)
	local granted = false
	if Config.devAllow[player.UserId] then
		for _, itemId in ipairs(Equipment.devLoadout) do
			if (p.inventory[itemId] or 0) <= 0 and Inventory.def(itemId) then
				p.inventory[itemId] = 1
				granted = true
			end
		end
		if not p.equipped.pick and Inventory.owned(player, Equipment.defaultPick) then
			Inventory.equip(player, Equipment.defaultPick)
		end
	end

	player.CharacterAdded:Connect(function()
		task.wait(Equipment.reapplyDelay)
		Inventory.applyEffects(player)
		Inventory.push(player)
	end)

	if player.Character then
		Inventory.applyEffects(player)
	end
	Inventory.push(player)
	if granted then
		Save.save(player)
	end
end

function Inventory.start()
	getInventory.OnServerInvoke = function(player)
		return Inventory.state(player)
	end

	equipItem.OnServerEvent:Connect(function(player, itemId)
		if type(itemId) ~= 'string' then
			return
		end
		print('[BETA] equip request ' .. itemId .. ' from ' .. player.Name)
		local ok, reason = Inventory.toggle(player, itemId)
		if not ok and reason then
			Save.toast(player, reason)
		end
	end)
end

return Inventory