-- Loadout hotbar. Reads the server's inventory and asks the server to equip.
-- Nothing is decided here: the server owns the items and the effects.

local Players = game:GetService('Players')
local ReplicatedStorage = game:GetService('ReplicatedStorage')

local player = Players.LocalPlayer
local playerGui = player:WaitForChild('PlayerGui')
local remotes = ReplicatedStorage:WaitForChild('BETA_Remotes')
local getInventory = remotes:WaitForChild('BETA_GetInventory')
local equipItem = remotes:WaitForChild('BETA_EquipItem')
local inventoryChanged = remotes:WaitForChild('BETA_InventoryChanged')

local view=require(script.Parent.Parent.FieldBag)
local function render(state)
	view.setEquipment(state and state.items or {},function(id) equipItem:FireServer(id) end)
end
local ok, state = pcall(function()
	return getInventory:InvokeServer()
end)
render(if ok then state else nil)

inventoryChanged.OnClientEvent:Connect(render)
player.CharacterAdded:Connect(function()
	local again, fresh = pcall(function()
		return getInventory:InvokeServer()
	end)
	if again then
		render(fresh)
	end
end)