-- StarterPlayerScripts/BetaClient/GearPanel
-- The girl gear panel: three sockets, the item in each, its grade colour and its one stat, plus
-- two weak buttons. It never decides anything: the server fits the item and returns the state.
-- Opened from the girl card (the GEAR button) or with G, and kept small on the right so it is
-- out of the way while mining.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local remotes = ReplicatedStorage:WaitForChild("GearRemotes")

local gui = Instance.new("ScreenGui")
gui.Name = "GearGui"
gui.ResetOnSpawn = false
gui.DisplayOrder = 6
gui.Parent = playerGui

local function corner(parent, r)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, r)
	c.Parent = parent
end
local function stroke(parent, t, color)
	local s = Instance.new("UIStroke")
	s.Thickness = t
	s.Color = color
	s.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	s.Parent = parent
end
local function text(parent, value, size, color, font)
	local l = Instance.new("TextLabel")
	l.BackgroundTransparency = 1
	l.Text = value
	l.TextSize = size
	l.Font = font or Enum.Font.GothamBold
	l.TextColor3 = color or Color3.fromRGB(255, 255, 255)
	l.TextXAlignment = Enum.TextXAlignment.Left
	l.Size = UDim2.fromScale(1, 1)
	l.Parent = parent
	return l
end

local panel = Instance.new("Frame")
panel.Name = "GearPanel"
panel.AnchorPoint = Vector2.new(1, 0.5)
panel.Position = UDim2.new(1, -16, 0.52, 0)
panel.Size = UDim2.fromOffset(352, 336)
panel.BackgroundColor3 = Color3.fromRGB(20, 18, 30)
panel.BackgroundTransparency = 0.04
panel.Visible = false
panel.Parent = gui
corner(panel, 14)
stroke(panel, 3, Color3.fromRGB(120, 90, 190))

local header = text(panel, "GIRL GEAR", 22, Color3.fromRGB(255, 240, 210), Enum.Font.GothamBlack)
header.Position = UDim2.fromOffset(14, 8)
header.Size = UDim2.fromOffset(220, 26)

local close = Instance.new("TextButton")
close.Size = UDim2.fromOffset(28, 28)
close.Position = UDim2.new(1, -38, 0, 8)
close.BackgroundColor3 = Color3.fromRGB(50, 44, 66)
close.Text = "X"
close.Font = Enum.Font.GothamBlack
close.TextSize = 16
close.TextColor3 = Color3.fromRGB(255, 255, 255)
close.AutoButtonColor = false
close.Parent = panel
corner(close, 8)

-- girl tabs
local tabs = {}
local tabRow = Instance.new("Frame")
tabRow.BackgroundTransparency = 1
tabRow.Position = UDim2.fromOffset(12, 38)
tabRow.Size = UDim2.fromOffset(328, 32)
tabRow.Parent = panel
local layout = Instance.new("UIListLayout")
layout.FillDirection = Enum.FillDirection.Horizontal
layout.Padding = UDim.new(0, 6)
layout.Parent = tabRow

local function makeTab(girl)
	local b = Instance.new("TextButton")
	b.Size = UDim2.fromOffset(96, 30)
	b.BackgroundColor3 = Color3.fromRGB(44, 40, 58)
	b.Text = girl.name
	b.Font = Enum.Font.GothamBlack
	b.TextSize = 16
	b.TextColor3 = Color3.fromRGB(220, 215, 235)
	b.AutoButtonColor = false
	b.Parent = tabRow
	corner(b, 8)
	tabs[girl.id] = b
	return b
end

-- socket rows
local rows = {}
local state = { girls = {} }
local activeGirl = "miner"
local api = {}
local function makeRow(index, label, accent)
	local row = Instance.new("Frame")
	row.BackgroundColor3 = Color3.fromRGB(32, 29, 44)
	row.Position = UDim2.fromOffset(12, 80 + (index - 1) * 62)
	row.Size = UDim2.fromOffset(328, 56)
	row.Parent = panel
	corner(row, 10)

	local chip = Instance.new("Frame")
	chip.Position = UDim2.fromOffset(8, 8)
	chip.Size = UDim2.fromOffset(40, 40)
	chip.BackgroundColor3 = accent
	chip.Parent = row
	corner(chip, 8)
	local grade = text(chip, "--", 18, Color3.fromRGB(25, 22, 32), Enum.Font.GothamBlack)
	grade.TextXAlignment = Enum.TextXAlignment.Center

	local part = text(row, label, 15, Color3.fromRGB(180, 172, 200), Enum.Font.GothamBold)
	part.Position = UDim2.fromOffset(56, 5)
	part.Size = UDim2.fromOffset(120, 18)

	local item = text(row, "empty", 16, Color3.fromRGB(255, 248, 236), Enum.Font.GothamBold)
	item.Position = UDim2.fromOffset(56, 23)
	item.Size = UDim2.fromOffset(260, 20)

	local stat = text(row, "", 13, Color3.fromRGB(150, 220, 200), Enum.Font.GothamMedium)
	stat.Position = UDim2.fromOffset(56, 41)
	stat.Size = UDim2.fromOffset(260, 16)

	local button = Instance.new("TextButton")
	button.Size = UDim2.fromOffset(74, 22)
	button.Position = UDim2.new(1, -82, 0, 17)
	button.BackgroundColor3 = Color3.fromRGB(58, 52, 78)
	button.Text = "FIT"
	button.Font = Enum.Font.GothamBold
	button.TextSize = 13
	button.TextColor3 = Color3.fromRGB(230, 226, 240)
	button.AutoButtonColor = false
	button.Parent = row
	corner(button, 6)

	rows[index] = { frame = row, chip = chip, grade = grade, item = item, stat = stat, button = button, part = part }
	return rows[index]
end

local status = text(panel, "", 13, Color3.fromRGB(255, 214, 120), Enum.Font.GothamMedium)
status.Position = UDim2.fromOffset(14, 268)
status.Size = UDim2.fromOffset(324, 16)
status.TextWrapped = true

local function makeButton(value, x, color, width)
	local b = Instance.new("TextButton")
	b.Size = UDim2.fromOffset(width, 34)
	b.Position = UDim2.fromOffset(x, 292)
	b.BackgroundColor3 = color
	b.Text = value
	b.Font = Enum.Font.GothamBlack
	b.TextSize = 15
	b.TextColor3 = Color3.fromRGB(255, 255, 255)
	b.AutoButtonColor = false
	b.Parent = panel
	corner(b, 9)
	stroke(b, 2, Color3.fromRGB(0, 0, 0))
	return b
end

local fitBest = makeButton("EQUIP BEST", 12, Color3.fromRGB(120, 70, 200), 162)
local takeOff = makeButton("TAKE ALL OFF", 180, Color3.fromRGB(90, 84, 104), 160)

local function rowFor(girl, index)
	return girl and girl.sockets and girl.sockets[index]
end

-- the row buttons read the girl that is open now, not the one that built the row
local function liveGirl()
	for _, g in ipairs(state.girls or {}) do
		if g.id == activeGirl then
			return g
		end
	end
	return nil
end

local function applyState(s)
	if type(s) ~= "table" or not s.girls then
		return
	end
	state = s
	-- the tabs match the girls the server sent
	for _, girl in ipairs(s.girls) do
		if not tabs[girl.id] then
			makeTab(girl)
		end
		local tab = tabs[girl.id]
		local chosen = girl.id == activeGirl
		tab.BackgroundColor3 = if chosen then Color3.fromRGB(120, 70, 200) else Color3.fromRGB(44, 40, 58)
		if not tab:GetAttribute("Wired") then
			tab:SetAttribute("Wired", true)
			tab.MouseButton1Click:Connect(function()
				activeGirl = girl.id
				if api.refresh then
					api.refresh()
				end
			end)
		end
	end
	local girl = nil
	for _, g in ipairs(s.girls) do
		if g.id == activeGirl then
			girl = g
		end
	end
	if not girl then
		return
	end
	for i = 1, 3 do
		local data = rowFor(girl, i)
		local row = rows[i]
		if not row then
			local accent = data and data.colour or Color3.fromRGB(70, 68, 80)
			row = makeRow(i, data and string.upper(data.part) or "SOCKET", accent)
			row.button.MouseButton1Click:Connect(function()
				local socket = (rowFor(liveGirl(), i) or {}).id
				if not socket then
					return
				end
				local ok, fresh = pcall(function()
					return remotes.Equip:InvokeServer(activeGirl, socket)
				end)
				if ok then
					applyState(fresh)
					status.Text = tostring(fresh.line or "")
				end
			end)
		end
		if data then
			row.part.Text = string.upper(data.part) .. "  -  " .. string.upper(data.stat)
			row.grade.Text = if data.grade ~= "" then data.grade else "--"
			row.chip.BackgroundColor3 = data.colour
			row.item.Text = data.label
			if data.value > 0 then
				row.stat.Text = string.format("+%d %s", data.value, data.stat)
			else
				row.stat.Text = string.format("%d carried", data.carried or 0)
			end
		end
	end
	status.Text = string.format("%s  |  health %d  |  charge %d  |  tool +%d a hit", girl.name, girl.health, girl.charge,
		girl.dustPerHit)
end

local function refresh()
	local ok, s = pcall(function()
		return remotes.State:InvokeServer()
	end)
	if ok then
		applyState(s)
	end
end
api.refresh = refresh

fitBest.MouseButton1Click:Connect(function()
	local ok, fresh = pcall(function()
		return remotes.Best:InvokeServer(activeGirl)
	end)
	if ok then
		applyState(fresh)
		status.Text = string.format("%s: %s", string.upper(activeGirl), tostring(fresh.line or ""))
	end
end)

takeOff.MouseButton1Click:Connect(function()
	local ok, fresh = pcall(function()
		return remotes.Clear:InvokeServer(activeGirl)
	end)
	if ok then
		applyState(fresh)
		status.Text = string.format("%s: every item off", string.upper(activeGirl))
	end
end)

close.MouseButton1Click:Connect(function()
	panel.Visible = false
end)

-- opened from the girl card, or with G
local openEvent = Instance.new("BindableEvent")
openEvent.Name = "GearOpen"
openEvent.Parent = ReplicatedStorage
openEvent.Event:Connect(function(girlId)
	if girlId then
		activeGirl = tostring(girlId)
	end
	refresh()
	panel.Visible = true
	panel.Position = UDim2.new(1, 24, 0.52, 0)
	TweenService:Create(panel, TweenInfo.new(0.22, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {
		Position = UDim2.new(1, -16, 0.52, 0),
	}):Play()
end)

UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.KeyCode == Enum.KeyCode.G then
		if panel.Visible then
			panel.Visible = false
		else
			refresh()
			panel.Visible = true
		end
	end
	if input.KeyCode == Enum.KeyCode.Escape and panel.Visible then
		panel.Visible = false
	end
end)

task.spawn(function()
	task.wait(2)
	refresh()
end)

return "GearPanel ready"
