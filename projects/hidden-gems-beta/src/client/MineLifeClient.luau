-- StarterPlayerScripts/BetaClient/MineLifeClient
-- The small health bar in the bottom left, and the swing. The server owns damage, the health
-- value and the dust; this file only draws the bar and sends the swing.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local gui = Instance.new("ScreenGui")
gui.Name = "MineLifeHud"
gui.ResetOnSpawn = false
gui.Parent = playerGui

local function corner(parent, radius)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, radius)
	c.Parent = parent
end

local bar = Instance.new("Frame")
bar.Name = "HealthBar"
bar.AnchorPoint = Vector2.new(0, 1)
bar.Position = UDim2.new(0, 16, 1, -92)
bar.Size = UDim2.fromOffset(250, 42)
bar.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
bar.BackgroundTransparency = 0.12
bar.BorderSizePixel = 0
bar.Parent = gui
corner(bar, 10)

local frame = Instance.new("Frame")
frame.Name = "Track"
frame.Position = UDim2.fromOffset(40, 12)
frame.Size = UDim2.fromOffset(196, 20)
frame.BackgroundColor3 = Color3.fromRGB(46, 48, 58)
frame.BorderSizePixel = 0
frame.Parent = bar
corner(frame, 8)

local fill = Instance.new("Frame")
fill.Name = "Fill"
fill.Size = UDim2.fromScale(1, 1)
fill.BackgroundColor3 = Color3.fromRGB(140, 226, 152)
fill.BorderSizePixel = 0
fill.Parent = frame
corner(fill, 8)

local hpText = Instance.new("TextLabel")
hpText.Name = "Value"
hpText.AnchorPoint = Vector2.new(1, 0.5)
hpText.Position = UDim2.new(1, -6, 0.5, 0)
hpText.Size = UDim2.fromOffset(70, 20)
hpText.BackgroundTransparency = 1
hpText.Font = Enum.Font.GothamBold
hpText.TextSize = 18
hpText.TextXAlignment = Enum.TextXAlignment.Right
hpText.TextColor3 = Color3.fromRGB(24, 26, 32)
hpText.Text = "100"
hpText.Parent = frame

-- a drawn heart, so the bar reads without a word
local heart = Instance.new("Frame")
heart.Name = "Heart"
heart.Position = UDim2.fromOffset(10, 11)
heart.Size = UDim2.fromOffset(22, 20)
heart.BackgroundTransparency = 1
heart.Parent = bar
local lid = Instance.new("Frame")
lid.Position = UDim2.fromOffset(4, 1)
lid.Size = UDim2.fromOffset(6, 6)
lid.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
lid.BorderSizePixel = 0
lid.Parent = heart
corner(lid, 100)
local rid = Instance.new("Frame")
rid.Position = UDim2.fromOffset(12, 1)
rid.Size = UDim2.fromOffset(6, 6)
rid.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
rid.BorderSizePixel = 0
rid.Parent = heart
corner(rid, 100)
local body = Instance.new("Frame")
body.Position = UDim2.fromOffset(4, 4)
body.Size = UDim2.fromOffset(14, 13)
body.Rotation = 45
body.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
body.BorderSizePixel = 0
body.Parent = heart
corner(body, 3)

local function healthColor(h: number): Color3
	if h > 60 then
		return Color3.fromRGB(140, 226, 152)
	elseif h > 30 then
		return Color3.fromRGB(252, 214, 118)
	end
	return Color3.fromRGB(242, 126, 110)
end

local lastShown = 100
RunService.RenderStepped:Connect(function()
	local h = player:GetAttribute("Mine_Health")
	if type(h) ~= "number" then h = 100 end
	h = math.clamp(h, 0, 100)
	if math.abs(h - lastShown) > 0.01 then
		lastShown = h
		fill:TweenSize(UDim2.fromScale(h / 100, 1), Enum.EasingDirection.Out, Enum.EasingStyle.Quad, 0.18, true)
		fill.BackgroundColor3 = healthColor(h)
		hpText.Text = tostring(math.floor(h + 0.5))
	end
end)

-- A button, so the swing has a trigger that works with a mouse, a finger and a gamepad.
local swingButton = Instance.new("TextButton")
swingButton.Name = "Swing"
swingButton.AnchorPoint = Vector2.new(1, 1)
swingButton.Position = UDim2.new(1, -16, 1, -92)
swingButton.Size = UDim2.fromOffset(118, 56)
swingButton.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
swingButton.Text = "SWING"
swingButton.Font = Enum.Font.GothamBlack
swingButton.TextSize = 20
swingButton.TextColor3 = Color3.fromRGB(40, 22, 20)
swingButton.AutoButtonColor = true
swingButton.Parent = gui
corner(swingButton, 12)

-- The swing. The arc is drawn on this client only; the hit and the damage are on the server.
local remotes = ReplicatedStorage:WaitForChild("MineLifeRemotes", 30)
local canSwing = true
local function arc()
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not root then return end
	local wedge = Instance.new("Part")
	wedge.Name = "SwingArc"
	wedge.Size = Vector3.new(7, 0.25, 3)
	wedge.Shape = Enum.PartType.Cylinder
	wedge.CFrame = CFrame.new(root.Position + root.CFrame.LookVector * 5 + Vector3.new(0, 1, 0)) * CFrame.Angles(0, 0, math.rad(90))
	wedge.Color = Color3.fromRGB(252, 214, 118)
	wedge.Material = Enum.Material.Neon
	wedge.Transparency = 0.45
	wedge.Anchored = true
	wedge.CanCollide = false
	wedge.CanQuery = false
	wedge.Parent = workspace
	TweenService:Create(wedge, TweenInfo.new(0.22), { Transparency = 1, Size = Vector3.new(9, 0.25, 4) }):Play()
	task.delay(0.24, function()
		wedge:Destroy()
	end)
end

local function swing()
	if not canSwing then return end
	local ch = player.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	if not hum or hum.Health <= 0 then return end
	canSwing = false
	if remotes then
		local ev = remotes:FindFirstChild("Swing")
		if ev then
			ev:FireServer()
		end
	end
	arc()
	task.delay(0.34, function()
		canSwing = true
	end)
end

swingButton.MouseButton1Click:Connect(function()
	swing()
end)

UserInputService.InputBegan:Connect(function(input, processed)
	if processed then return end
	if input.UserInputType == Enum.UserInputType.MouseButton1
		or input.UserInputType == Enum.UserInputType.Touch
		or input.KeyCode == Enum.KeyCode.F then
		swing()
	end
end)

return "MineLifeClient ready"
