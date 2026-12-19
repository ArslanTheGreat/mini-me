-- StarterPlayerScripts/BetaClient/GearPanel
-- The girl gear panel: three sockets, the item in each, its grade colour and its one stat, plus
-- two weak buttons. It never decides anything: the server fits the item and returns the state.
-- Opened from the girl card (the GEAR button) or with K, and kept small on the right so it is
-- out of the way while mining.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local CloseButton = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CloseButton"))
local function findWait(parent: Instance, name: string)
	local found = parent:FindFirstChild(name)
	while not found do
		task.wait(0.5)
		found = parent:FindFirstChild(name)
	end
	return found
end
local remotes = findWait(ReplicatedStorage, "GearRemotes")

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

local function finiteNumber(value, fallback: number): number
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return fallback
	end
	return value
end

local function screenWidth(): number
	local camera = workspace.CurrentCamera
	-- A missing camera early in load must not assume a 1280 screen: a 320 phone then gets a 296 px panel.
	if not camera then
		return 320
	end
	local viewport = camera.ViewportSize
	if typeof(viewport) ~= "Vector2" then
		return 320
	end
	return finiteNumber(camera and camera.ViewportSize.X or 320, 320)
end
local function panelWidth(): number
	return math.min(352, math.max(240, screenWidth() - 24))
end
local function innerWidth(): number
	return panelWidth() - 24
end
local function rightOffset(): number
	return if screenWidth() - panelWidth() <= 24 then 12 else 16
end

local panel = Instance.new("Frame")
panel.Name = "GearPanel"
panel.AnchorPoint = Vector2.new(1, 0.5)
panel.Position = UDim2.new(1, -rightOffset(), 0.52, 0)
panel.Size = UDim2.fromOffset(panelWidth(), 410)
panel.BackgroundColor3 = Color3.fromRGB(20, 18, 30)
panel.BackgroundTransparency = 0.04
panel.Visible = false
panel.Parent = gui
corner(panel, 14)
stroke(panel, 3, Color3.fromRGB(120, 90, 190))

local header = text(panel, "GIRL GEAR", 22, Color3.fromRGB(255, 240, 210), Enum.Font.GothamBlack)
header.Position = UDim2.fromOffset(14, 8)
header.Size = UDim2.fromOffset(220, 26)

-- Pass 144: the one close button, 100 x 26 in the top right corner, from Shared/CloseButton
local close = CloseButton.make(panel)

-- girl tabs
local tabs = {}
local tabRow = Instance.new("Frame")
tabRow.BackgroundTransparency = 1
tabRow.Position = UDim2.fromOffset(12, 38)
	tabRow.Size = UDim2.fromOffset(innerWidth(), 44)
tabRow.Parent = panel
local layout = Instance.new("UIListLayout")
layout.FillDirection = Enum.FillDirection.Horizontal
layout.Padding = UDim.new(0, 6)
layout.Parent = tabRow

local function makeTab(girl)
	local b = Instance.new("TextButton")
	b.Size = UDim2.fromOffset(math.floor((innerWidth() - 12) / 3), 44)
	b.BackgroundColor3 = Color3.fromRGB(44, 40, 58)
	b.Text = girl.name
	b.Font = Enum.Font.GothamBlack
	b.TextSize = 16
	b.TextColor3 = Color3.fromRGB(220, 215, 235)
	b.TextTruncate = Enum.TextTruncate.AtEnd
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
	row.Position = UDim2.fromOffset(12, 88 + (index - 1) * 80)
	row.Size = UDim2.fromOffset(innerWidth(), 76)
	row.Parent = panel
	corner(row, 10)

	local chip = Instance.new("Frame")
	chip.Position = UDim2.fromOffset(8, 18)
	chip.Size = UDim2.fromOffset(40, 40)
	chip.BackgroundColor3 = accent
	chip.Parent = row
	corner(chip, 8)
	local grade = text(chip, "--", 18, Color3.fromRGB(25, 22, 32), Enum.Font.GothamBlack)
	grade.TextXAlignment = Enum.TextXAlignment.Center

	local part = text(row, label, 15, Color3.fromRGB(180, 172, 200), Enum.Font.GothamBold)
	part.Position = UDim2.fromOffset(56, 8)
	part.Size = UDim2.fromOffset(120, 18)

	local item = text(row, "empty", 16, Color3.fromRGB(255, 248, 236), Enum.Font.GothamBold)
	item.Position = UDim2.fromOffset(56, 26)
	item.Size = UDim2.new(1, -150, 0, 20)
	item.TextTruncate = Enum.TextTruncate.AtEnd

	local stat = text(row, "", 13, Color3.fromRGB(150, 220, 200), Enum.Font.GothamMedium)
	stat.Position = UDim2.fromOffset(56, 46)
	stat.Size = UDim2.new(1, -150, 0, 18)

	local button = Instance.new("TextButton")
	button.Size = UDim2.fromOffset(74, 44)
	button.Position = UDim2.new(1, -82, 0, 16)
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
status.Position = UDim2.fromOffset(14, 330)
status.Size = UDim2.fromOffset(panelWidth() - 28, 18)
status.TextWrapped = true

local function makeButton(value, slot, color)
	local width = math.floor((innerWidth() - 6) / 2)
	local b = Instance.new("TextButton")
	b.Size = UDim2.fromOffset(width, 44)
	b.Position = UDim2.fromOffset(12 + slot * (width + 6), 354)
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

local fitBest = makeButton("EQUIP BEST", 0, Color3.fromRGB(120, 70, 200))
local takeOff = makeButton("TAKE ALL OFF", 1, Color3.fromRGB(90, 84, 104))

local function layout()
	local w = panelWidth()
	local inner = w - 24
	panel.Size = UDim2.fromOffset(w, 410)
	panel.Position = UDim2.new(1, -rightOffset(), 0.52, 0)
	-- The 100 px close button sits 6 px inside the right edge; keep a 6 px gap so the header never runs under it.
	header.Size = UDim2.fromOffset(math.max(80, w - 126), 26)
	tabRow.Size = UDim2.fromOffset(inner, 44)
	for _, b in pairs(tabs) do
		b.Size = UDim2.fromOffset(math.floor((inner - 12) / 3), 44)
	end
	for i = 1, 3 do
		local row = rows[i]
		if row then
			row.frame.Position = UDim2.fromOffset(12, 88 + (i - 1) * 80)
			row.frame.Size = UDim2.fromOffset(inner, 76)
		end
	end
	status.Position = UDim2.fromOffset(14, 330)
	status.Size = UDim2.fromOffset(w - 28, 18)
	local bw = math.floor((inner - 6) / 2)
	fitBest.Size = UDim2.fromOffset(bw, 44)
	fitBest.Position = UDim2.fromOffset(12, 354)
	takeOff.Size = UDim2.fromOffset(bw, 44)
	takeOff.Position = UDim2.fromOffset(12 + bw + 6, 354)
end
local boundCamera = nil
local hasBound = false
local viewportConnection = nil
local function bindCamera()
	local camera = workspace.CurrentCamera
	if hasBound and camera == boundCamera then
		return
	end
	hasBound = true
	if viewportConnection then
		viewportConnection:Disconnect()
		viewportConnection = nil
	end
	boundCamera = camera
	if camera and camera.GetPropertyChangedSignal then
		viewportConnection = camera:GetPropertyChangedSignal("ViewportSize"):Connect(layout)
	end
	layout()
end
workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)
bindCamera()

local function rowFor(girl, index)
	if type(girl) ~= "table" or type(girl.sockets) ~= "table" then
		return nil
	end
	local data = girl.sockets[index]
	return if type(data) == "table" then data else nil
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
	if type(s) ~= "table" or type(s.girls) ~= "table" then
		return
	end
	local girls = {}
	for _, girl in ipairs(s.girls) do
		if type(girl) == "table" and girl.id ~= nil then
			if type(girl.id) == "string" and girl.id ~= "" then
				if type(girl.name) == "string" and type(girl.health) == "number" and girl.health == girl.health and math.abs(girl.health) ~= math.huge and type(girl.charge) == "number" and girl.charge == girl.charge and math.abs(girl.charge) ~= math.huge and type(girl.dustPerHit) == "number" and girl.dustPerHit == girl.dustPerHit and math.abs(girl.dustPerHit) ~= math.huge then
					table.insert(girls, girl)
				end
			end
		end
	end
	s.girls = girls
	state = s
	local keep = {}
	for _, girl in ipairs(girls) do
		keep[girl.id] = true
	end
	local stale = {}
	for id in pairs(tabs) do
		if not keep[id] then
			table.insert(stale, id)
		end
	end
	for _, id in ipairs(stale) do
		local tab = tabs[id]
		if tab then
			tab:Destroy()
		end
		tabs[id] = nil
	end
	if not keep[activeGirl] then
		activeGirl = girls[1] and girls[1].id or activeGirl
	end
	if #girls == 0 then
		return
	end
	-- the tabs match the girls the server sent
	for _, girl in ipairs(girls) do
		if not tabs[girl.id] then
			makeTab(girl)
		end
		local tab = tabs[girl.id]
		local chosen = girl.id == activeGirl
		tab.BackgroundColor3 = if chosen then Color3.fromRGB(120, 70, 200) else Color3.fromRGB(44, 40, 58)
		if not tab:GetAttribute("Wired") then
			tab:SetAttribute("Wired", true)
			tab.Activated:Connect(function()
				activeGirl = girl.id
				if api.refresh then
					api.refresh()
				end
			end)
		end
	end
	local girl = nil
	for _, g in ipairs(girls) do
		if g.id == activeGirl then
			girl = g
		end
	end
	if not girl then
		return
	end
	for i = 1, 3 do
		local data = rowFor(girl, i)
		local partName, statName, gradeName, itemLabel = "SOCKET", "", "--", "empty"
		local accent = Color3.fromRGB(70, 68, 80)
		local value, carried = 0, 0
		if data then
			partName = if type(data.part) == "string" and data.part ~= "" then string.upper(data.part) else "SOCKET"
			statName = if type(data.stat) == "string" then data.stat else ""
			gradeName = if type(data.grade) == "string" and data.grade ~= "" then data.grade else "--"
			itemLabel = if type(data.label) == "string" then data.label else "empty"
			value = if type(data.value) == "number" and data.value == data.value and data.value ~= math.huge and data.value ~= -math.huge then math.floor(data.value) else 0
			carried = if type(data.carried) == "number" and data.carried == data.carried and data.carried ~= math.huge and data.carried ~= -math.huge then math.floor(data.carried) else 0
			if typeof(data.colour) == "Color3" then
				accent = data.colour
			end
		end
		local row = rows[i]
		if not row then
			row = makeRow(i, partName, accent)
			row.button.Activated:Connect(function()
				local socket = (rowFor(liveGirl(), i) or {}).id
				if type(socket) ~= "string" or socket == "" then
					return
				end
				local ok, fresh = pcall(function()
					return remotes.Equip:InvokeServer(activeGirl, socket)
				end)
				if ok and type(fresh) == "table" then
					applyState(fresh)
					status.Text = tostring(fresh.line or "")
				end
			end)
		end
		if data then
			row.part.Text = partName .. "  -  " .. string.upper(statName)
			row.grade.Text = gradeName
			row.chip.BackgroundColor3 = accent
			row.item.Text = itemLabel
			if value > 0 then
				row.stat.Text = string.format("+%d %s", value, statName)
			else
				row.stat.Text = string.format("%d carried", carried)
			end
		else
			row.part.Text = "SOCKET"
			row.grade.Text = "--"
			row.chip.BackgroundColor3 = Color3.fromRGB(70, 68, 80)
			row.item.Text = "empty"
			row.stat.Text = ""
		end
	end
	local healthInt = math.floor(girl.health)
	local chargeInt = math.floor(girl.charge)
	local dustInt = math.floor(girl.dustPerHit)
	status.Text = string.format("%s  |  health %d  |  charge %d  |  tool +%d a hit", girl.name, healthInt, chargeInt, dustInt)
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

fitBest.Activated:Connect(function()
	local ok, fresh = pcall(function()
		return remotes.Best:InvokeServer(activeGirl)
	end)
	if ok and type(fresh) == "table" then
		applyState(fresh)
		status.Text = string.format("%s: %s", string.upper(activeGirl), tostring(fresh.line or ""))
	end
end)

takeOff.Activated:Connect(function()
	local ok, fresh = pcall(function()
		return remotes.Clear:InvokeServer(activeGirl)
	end)
	if ok and type(fresh) == "table" then
		applyState(fresh)
		status.Text = string.format("%s: every item off", string.upper(activeGirl))
	end
end)

close.Activated:Connect(function()
	panel.Visible = false
end)

-- opened from the girl card, or with K (G belongs to QualityClient)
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
		Position = UDim2.new(1, -rightOffset(), 0.52, 0),
	}):Play()
end)

UserInputService.InputBegan:Connect(function(input, processed)
	if processed or UserInputService:GetFocusedTextBox() ~= nil then
		return
	end
	if input.KeyCode == Enum.KeyCode.K then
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
