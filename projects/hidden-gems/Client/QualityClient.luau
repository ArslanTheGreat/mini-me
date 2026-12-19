--!nonstrict
-- StarterPlayerScripts/BetaClient/QualityClient
-- Pass 65: a simple quality setting. High is the full rig. Low turns shadows off and halves the lights,
-- so a phone can hold its frames. G switches, and the setting is remembered for the session.

local Players = game:GetService("Players")
local _Lighting = game:GetService("Lighting")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local CloseButton = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CloseButton"))
local low = false
local savedLights = {}
local savedShadows = {}
local lowConns = {}
local nextLightIndex = 0
local ROW = nil
local paintRow

local function finiteNumber(value, fallback: number): number
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return fallback
	end
	return value
end

local function lowPart(d)
	if not d:IsA("BasePart") or not d.CastShadow then
		return
	end
	savedShadows[d] = true
	d.CastShadow = false
end

local function lowLight(l, index)
	local was = savedLights[l]
	if was == nil then
		was = l.Enabled
		savedLights[l] = was
	end
	l.Enabled = was == true and (index % 2 == 0)
end

local function disconnectLow()
	for _, c in ipairs(lowConns) do
		c:Disconnect()
	end
	table.clear(lowConns)
end

-- Pass 168: LOW saves the exact light and shadow state it changes, restores it on HIGH and applies
-- the same rule to parts and lights that arrive later. The old code never restored CastShadow and
-- stopped after 4,000 parts.
local function connectLow()
	if #lowConns > 0 then
		return
	end
	table.insert(lowConns, workspace.DescendantAdded:Connect(function(d)
		if not low then
			return
		end
		if d:IsA("BasePart") then
			lowPart(d)
		elseif d:IsA("PointLight") or d:IsA("SpotLight") or d:IsA("SurfaceLight") then
			nextLightIndex += 1
			lowLight(d, nextLightIndex)
		end
	end))
	table.insert(lowConns, workspace.DescendantRemoving:Connect(function(d)
		savedShadows[d] = nil
		savedLights[d] = nil
	end))
end

local function setLow(on)
	on = on == true
	if low == on then
		return
	end
	local total = 0
	if on then
		low = true
		nextLightIndex = 0
		-- Pass 174: one workspace walk collects the lights and drops part shadows instead of two full scans.
		local lights = {}
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:IsA("PointLight") or d:IsA("SpotLight") or d:IsA("SurfaceLight") then
				table.insert(lights, d)
			elseif d:IsA("BasePart") then
				lowPart(d)
			end
		end
		for i, l in ipairs(lights) do
			nextLightIndex = i
			lowLight(l, i)
		end
		total = nextLightIndex
		connectLow()
	else
		low = false
		disconnectLow()
		for _ in pairs(savedLights) do
			total += 1
		end
		for part in pairs(savedShadows) do
			if part.Parent then
				part.CastShadow = true
			end
		end
		for light, wasEnabled in pairs(savedLights) do
			if light.Parent then
				light.Enabled = wasEnabled
			end
		end
		table.clear(savedShadows)
		table.clear(savedLights)
	end
	-- Pass 135: this used to write Lighting.GlobalShadows and ShadowSoftness, which is a per-player light and
	-- one of the three client writers. The light is the server's now; LOW only culls lights and part shadows.
	if ROW and ROW.root and ROW.root.Visible then
		paintRow()
	end
	print(string.format("[Quality] %s: %d of %d lights on, part shadows %s; the light itself is the server's",
		on and "LOW" or "HIGH", on and math.floor(total / 2) or total, total, on and "off" or "on"))
end

UserInputService.InputBegan:Connect(function(input, processed)
	if processed or UserInputService:GetFocusedTextBox() ~= nil then
		return
	end
	if input.KeyCode == Enum.KeyCode.G then
		setLow(not low)
	end
end)

Players.PlayerRemoving:Connect(function(left)
	if left == player and low then
		setLow(false)
	end
end)

-- Pass 90: no QUALITY button on the game view. It is one row in the settings panel with two states, and
-- G still switches it from anywhere.
local gui = player:WaitForChild("PlayerGui")

local function panelWidth(): number
	local camera = workspace.CurrentCamera
	local screen = finiteNumber(camera and camera.ViewportSize.X, 1280)
	return math.min(320, math.max(240, screen - 24))
end

local function placePanel()
	if ROW and ROW.root then
		ROW.root.Size = UDim2.fromOffset(panelWidth(), 132)
	end
end

paintRow = function()
	if not ROW then
		return
	end
	local isLow = low
	ROW.label.Text = "QUALITY"
	ROW.value.Text = isLow and "LOW" or "HIGH"
	ROW.value.BackgroundColor3 = isLow and Color3.fromRGB(58, 44, 22) or Color3.fromRGB(40, 58, 40)
end

local function openSettings()
	if ROW then
		ROW.root.Visible = true
		paintRow()
		return
	end
	local snipe = gui:WaitForChild("SnipeHud", 30)
	local parent = snipe or gui
	local panel = Instance.new("Frame")
	panel.Name = "HG_Settings"
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Position = UDim2.fromScale(0.5, 0.5)
	panel.Size = UDim2.fromOffset(panelWidth(), 132)
	panel.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
	panel.Parent = parent
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 12)
	c.Parent = panel
	local st = Instance.new("UIStroke")
	st.Color = Color3.fromRGB(186, 146, 84)
	st.Parent = panel
	local title = Instance.new("TextLabel")
	title.BackgroundTransparency = 1
	title.Position = UDim2.fromOffset(14, 8)
	title.Size = UDim2.new(1, -28, 0, 24)
	title.Font = Enum.Font.GothamBold
	title.TextSize = 15
	title.TextXAlignment = Enum.TextXAlignment.Left
	title.TextColor3 = Color3.fromRGB(246, 240, 230)
	title.Text = "SETTINGS"
	title.Parent = panel
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Position = UDim2.fromOffset(14, 44)
	label.Size = UDim2.new(1, -176, 0, 44)
	label.Font = Enum.Font.Gotham
	label.TextSize = 15
	label.TextXAlignment = Enum.TextXAlignment.Left
	label.TextColor3 = Color3.fromRGB(214, 201, 176)
	label.Text = "QUALITY"
	label.Parent = panel
	local value = Instance.new("TextButton")
	value.Name = "Quality"
	value.AnchorPoint = Vector2.new(1, 0)
	value.Position = UDim2.new(1, -14, 0, 44)
	value.Size = UDim2.fromOffset(120, 44)
	value.Font = Enum.Font.GothamBold
	value.TextSize = 15
	value.TextColor3 = Color3.fromRGB(246, 240, 230)
	value.Text = "HIGH"
	value.Parent = panel
	local vc = Instance.new("UICorner")
	vc.CornerRadius = UDim.new(0, 8)
	vc.Parent = value
	-- Pass 144: the one close button, 100 x 26 in the top right corner, from Shared/CloseButton
	local close = CloseButton.make(panel)
	close.Activated:Connect(function()
		panel.Visible = false
	end)
	value.Activated:Connect(function()
		setLow(not low)
		paintRow()
	end)
	ROW = { root = panel, label = label, value = value }
	paintRow()
	placePanel()
	print("[Quality] row lives in the settings panel: one row, two states, G still switches")
end

openSettings()
if ROW then
	ROW.root.Visible = false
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
		viewportConnection = camera:GetPropertyChangedSignal("ViewportSize"):Connect(placePanel)
	end
	placePanel()
end
if workspace.GetPropertyChangedSignal then
	workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)
end
bindCamera()

_G.HG_openSettings = openSettings

-- the SET button in the bottom row opens the settings panel
task.spawn(function()
	local snipe = gui:WaitForChild("SnipeHud", 30)
	local setButton = snipe and snipe:FindFirstChild("SET", true)
	if setButton and setButton:IsA("TextButton") then
		setButton.Activated:Connect(openSettings)
		print("[Quality] SET opens the settings panel")
	end
end)

-- Pass 174: no 0.5 s forever polling loop; the row repaints on open, on its own tap and whenever setLow runs.

print("[Quality] ready: G switches high and low, the row is in the settings panel. Low halves the lights and drops part shadows; HIGH restores both.")
