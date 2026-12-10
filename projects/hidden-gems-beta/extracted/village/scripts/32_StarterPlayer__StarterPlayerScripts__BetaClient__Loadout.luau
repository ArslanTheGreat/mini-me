-- StarterPlayer/StarterPlayerScripts/BetaClient/Loadout  [LocalScript]  enabled=True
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

local ACCENT = Color3.fromRGB(120, 220, 210)
local BASE = Color3.fromRGB(24, 28, 36)
local TEXT = Color3.fromRGB(235, 240, 250)

local gui = Instance.new('ScreenGui')
gui.Name = 'BETA_Loadout'
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.Parent = playerGui

local bar = Instance.new('Frame')
bar.Name = 'Hotbar'
bar.AnchorPoint = Vector2.new(0.5, 1)
bar.Position = UDim2.new(0.5, 0, 1, -18)
bar.Size = UDim2.new(1, -32, 0, 68)
bar.BackgroundTransparency = 1
bar.Parent = gui

local layout = Instance.new('UIListLayout')
layout.FillDirection = Enum.FillDirection.Horizontal
layout.HorizontalAlignment = Enum.HorizontalAlignment.Center
layout.VerticalAlignment = Enum.VerticalAlignment.Center
layout.Padding = UDim.new(0, 8)
layout.Parent = bar

local function clear()
	for _, child in ipairs(bar:GetChildren()) do
		if child:IsA('TextButton') then
			child:Destroy()
		end
	end
end

local function makeButton(item)
	local tint = item.tint or ACCENT
	local button = Instance.new('TextButton')
	button.Name = item.id
	button.Size = UDim2.fromOffset(134, 64)
	button.BackgroundColor3 = if item.equipped then BASE:Lerp(tint, 0.35) else BASE
	button.BackgroundTransparency = if item.equipped then 0.05 else 0.25
	button.BorderSizePixel = 0
	button.AutoButtonColor = true
	button.Font = Enum.Font.GothamMedium
	button.TextSize = 15
	button.TextColor3 = TEXT
	button.Text = ''
	button.Parent = bar

	local corner = Instance.new('UICorner')
	corner.CornerRadius = UDim.new(0, 10)
	corner.Parent = button

	-- Item colour chip with a simple shape: a slanted bar for a pick, a flat bar for a relic.
	local chip = Instance.new('Frame')
	chip.Name = 'Chip'
	chip.Size = UDim2.fromOffset(30, 30)
	chip.Position = UDim2.fromOffset(10, 17)
	chip.BackgroundColor3 = tint
	chip.BackgroundTransparency = 0.1
	chip.BorderSizePixel = 0
	chip.Parent = button

	local chipCorner = Instance.new('UICorner')
	chipCorner.CornerRadius = UDim.new(0, 8)
	chipCorner.Parent = chip

	local shape = Instance.new('Frame')
	shape.Name = 'Icon'
	shape.AnchorPoint = Vector2.new(0.5, 0.5)
	shape.Position = UDim2.fromScale(0.5, 0.5)
	shape.BackgroundColor3 = Color3.fromRGB(32, 25, 20)
	shape.BorderSizePixel = 0
	if item.kind == 'pick' then
		shape.Size = UDim2.fromOffset(4, 18)
		shape.Rotation = 38
	else
		shape.Size = UDim2.fromOffset(18, 6)
	end
	shape.Parent = chip

	local name = Instance.new('TextLabel')
	name.BackgroundTransparency = 1
	name.Size = UDim2.new(1, -48, 0, 20)
	name.Position = UDim2.fromOffset(46, 9)
	name.Font = Enum.Font.GothamMedium
	name.TextSize = 14
	name.TextXAlignment = Enum.TextXAlignment.Left
	name.TextTruncate = Enum.TextTruncate.AtEnd
	name.TextColor3 = TEXT
	name.Text = item.name
	name.Parent = button

	local state = Instance.new('TextLabel')
	state.BackgroundTransparency = 1
	state.Size = UDim2.new(1, -48, 0, 18)
	state.Position = UDim2.fromOffset(46, 31)
	state.Font = Enum.Font.Gotham
	state.TextSize = 12
	state.TextXAlignment = Enum.TextXAlignment.Left
	state.TextColor3 = if item.equipped then tint else Color3.fromRGB(150, 165, 190)
	state.Text = if item.equipped then 'Equipped' else 'Tap to equip'
	state.Parent = button

	button.Activated:Connect(function()
		equipItem:FireServer(item.id)
	end)
end

local function render(state)
	clear()
	local items = state and state.items or {}
	for _, item in ipairs(items) do
		makeButton(item)
	end
	bar.Visible = #items > 0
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