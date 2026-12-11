--!nonstrict
-- StarterPlayerScripts/BetaClient/PlayerMoves
-- Pass 85: sprint on the real Shift key with a phone button, and the owner's board button.
-- The base walk speed is only ever stored and restored, never changed for everyone.

local Players = game:GetService("Players")
local UserInputService = game:GetService("UserInputService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")
local SPRINT_MULTIPLIER = 1.5
local base = nil
local sprinting = false

local screen = Instance.new("ScreenGui")
screen.Name = "HG_Moves"
screen.ResetOnSpawn = false
screen.IgnoreGuiInset = true
screen.DisplayOrder = 6
screen.Parent = gui

local function humanoid()
	local c = player.Character
	return c and c:FindFirstChildOfClass("Humanoid")
end

local function baseSpeed(hum)
	if hum then
		if base == nil or base < 1 then
			base = hum.WalkSpeed
		end
		return base
	end
	return base or 16
end

local function apply()
	local hum = humanoid()
	if not hum then
		return
	end
	local b = baseSpeed(hum)
	hum.WalkSpeed = if sprinting then b * SPRINT_MULTIPLIER else b
end

local function press(on)
	sprinting = on
	apply()
end

function sprintSet(on)
	press(on)
end
_G.HG_sprint = press

-- the real key, held
UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.KeyCode == Enum.KeyCode.LeftShift or input.KeyCode == Enum.KeyCode.RightShift then
		press(true)
	end
end)
UserInputService.InputEnded:Connect(function(input)
	if input.KeyCode == Enum.KeyCode.LeftShift or input.KeyCode == Enum.KeyCode.RightShift then
		press(false)
	end
end)
player.CharacterAdded:Connect(function()
	base = nil
	task.wait(0.6)
	base = humanoid() and humanoid().WalkSpeed or 16
	press(false)
end)

-- phone: one button, held down
local sprintButton = Instance.new("TextButton")
sprintButton.Name = "Sprint"
sprintButton.Size = UDim2.new(0, 96, 0, 54)
sprintButton.Position = UDim2.new(1, -18, 1, -196)
sprintButton.AnchorPoint = Vector2.new(1, 1)
sprintButton.BackgroundColor3 = Color3.fromRGB(58, 44, 22)
sprintButton.TextColor3 = Color3.fromRGB(255, 232, 180)
sprintButton.Font = Enum.Font.GothamBold
sprintButton.TextScaled = true
sprintButton.Text = "SPRINT"
sprintButton.AutoButtonColor = true
sprintButton.Parent = screen
local corner = Instance.new("UICorner")
corner.CornerRadius = UDim.new(0, 10)
corner.Parent = sprintButton

sprintButton.MouseButton1Down:Connect(function()
	press(true)
end)
sprintButton.MouseButton1Up:Connect(function()
	press(false)
end)
sprintButton.MouseLeave:Connect(function()
	press(false)
end)

-- owner's board: the button exists only for a player whose attribute says he has one
local boardButton = Instance.new("TextButton")
boardButton.Name = "Board"
boardButton.Size = UDim2.new(0, 96, 0, 44)
boardButton.Position = UDim2.new(1, -18, 1, -256)
boardButton.AnchorPoint = Vector2.new(1, 1)
boardButton.BackgroundColor3 = Color3.fromRGB(74, 56, 40)
boardButton.TextColor3 = Color3.fromRGB(255, 232, 180)
boardButton.Font = Enum.Font.GothamBold
boardButton.TextScaled = true
boardButton.Text = "BOARD"
boardButton.Visible = false
boardButton.Parent = screen
local corner2 = Instance.new("UICorner")
corner2.CornerRadius = UDim.new(0, 10)
corner2.Parent = boardButton

local function boardRemote()
	return ReplicatedStorage:FindFirstChild("HGBoard")
end

boardButton.MouseButton1Click:Connect(function()
	local r = boardRemote()
	if r then
		r:FireServer("Toggle")
	end
end)

local function refreshBoard()
	boardButton.Visible = player:GetAttribute("HG_HasBoard") == true
	boardButton.Text = if player:GetAttribute("HG_Riding") then "DISMOUNT" else "BOARD"
end
player:GetAttributeChangedSignal("HG_HasBoard"):Connect(refreshBoard)
player:GetAttributeChangedSignal("HG_Riding"):Connect(refreshBoard)
task.wait(1)
refreshBoard()
