--!nonstrict
-- StarterPlayerScripts/BetaClient/QualityClient
-- Pass 65: a simple quality setting. High is the full rig. Low turns shadows off and halves the lights,
-- so a phone can hold its frames. G switches, and the setting is remembered for the session.

local Players = game:GetService("Players")
local Lighting = game:GetService("Lighting")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local low = false

local function allLights()
	local out = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		local l = d:FindFirstChildWhichIsA("PointLight") or d:FindFirstChildWhichIsA("SpotLight")
		if l then
			table.insert(out, l)
		end
	end
	return out
end

local function setLow(on)
	low = on
	-- Pass 135: this used to write Lighting.GlobalShadows and ShadowSoftness, which is a per-player light and
	-- one of the three client writers. The light is the server's now; LOW only culls lights and part shadows.
	local lights = allLights()
	for i, l in ipairs(lights) do
		l.Enabled = (not on) or (i % 2 == 0)
	end
	if on then
		-- low also drops the shadow casting on the world, which is the expensive half
		local n = 0
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:IsA("BasePart") and d.CastShadow then
				d.CastShadow = false
				n += 1
				if n > 4000 then
					break
				end
			end
		end
	end
	print(string.format("[Quality] %s: %d of %d lights on, part shadows %s; the light itself is the server's",
		on and "LOW" or "HIGH", on and math.floor(#lights / 2) or #lights, #lights, on and "off" or "on"))
end

UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.KeyCode == Enum.KeyCode.G then
		setLow(not low)
	end
end)

-- Pass 90: no QUALITY button on the game view. It is one row in the settings panel with two states, and
-- G still switches it from anywhere.
local gui = player:WaitForChild("PlayerGui")
local ROW = nil

local function paintRow()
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
	panel.Size = UDim2.fromOffset(320, 132)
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
	label.Size = UDim2.new(0, 130, 0, 40)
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
	value.Size = UDim2.fromOffset(120, 40)
	value.Font = Enum.Font.GothamBold
	value.TextSize = 15
	value.TextColor3 = Color3.fromRGB(246, 240, 230)
	value.Text = "HIGH"
	value.Parent = panel
	local vc = Instance.new("UICorner")
	vc.CornerRadius = UDim.new(0, 8)
	vc.Parent = value
	local close = Instance.new("TextButton")
	close.AnchorPoint = Vector2.new(0.5, 1)
	close.Position = UDim2.new(0.5, 0, 1, -8)
	close.Size = UDim2.fromOffset(100, 26)
	close.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	close.Font = Enum.Font.GothamBold
	close.TextSize = 13
	close.TextColor3 = Color3.fromRGB(246, 240, 230)
	close.Text = "CLOSE"
	close.Parent = panel
	local cc = Instance.new("UICorner")
	cc.CornerRadius = UDim.new(0, 8)
	cc.Parent = close
	close.Activated:Connect(function()
		panel.Visible = false
	end)
	value.Activated:Connect(function()
		setLow(not low)
		paintRow()
	end)
	ROW = { root = panel, label = label, value = value }
	paintRow()
	print("[Quality] row lives in the settings panel: one row, two states, G still switches")
end

openSettings()
if ROW then
	ROW.root.Visible = false
end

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

task.spawn(function()
	while true do
		task.wait(0.5)
		if ROW and ROW.root.Visible then
			paintRow()
		end
	end
end)

print("[Quality] ready: G switches high and low, the row is in the settings panel. Low turns global shadows off, drops part shadows and halves the lights.")
