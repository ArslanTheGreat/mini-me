-- StarterPlayer/StarterPlayerScripts/BetaClient/HUD  [LocalScript]  enabled=True
-- Minimal BETA HUD. Reads server attributes only; it never decides a reward.

local Players = game:GetService('Players')
local TweenService = game:GetService('TweenService')
local Config = require(game:GetService('ReplicatedStorage').Shared.Config)

local player = Players.LocalPlayer
local playerGui = player:WaitForChild('PlayerGui')

local gui = Instance.new('ScreenGui')
gui.Name = 'BETA_HUD'
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.Parent = playerGui

local panel = Instance.new('Frame')
panel.Size = UDim2.fromOffset(214, 74)
panel.Position = UDim2.new(0, 18, 1, -100)
panel.BackgroundColor3 = Color3.fromRGB(16, 18, 24)
panel.BackgroundTransparency = 0.2
panel.BorderSizePixel = 0
panel.Parent = gui

local corner = Instance.new('UICorner')
corner.CornerRadius = UDim.new(0, 10)
corner.Parent = panel

local cores = Instance.new('TextLabel')
cores.BackgroundTransparency = 1
cores.Size = UDim2.new(1, -20, 0, 26)
cores.Position = UDim2.fromOffset(12, 8)
cores.Font = Enum.Font.GothamMedium
cores.TextSize = 18
cores.TextXAlignment = Enum.TextXAlignment.Left
cores.TextColor3 = Color3.fromRGB(235, 240, 250)
cores.Text = 'Cores 0'
cores.Parent = panel

local pick = Instance.new('TextLabel')
pick.BackgroundTransparency = 1
pick.Size = UDim2.new(1, -20, 0, 20)
pick.Position = UDim2.fromOffset(12, 38)
pick.Font = Enum.Font.Gotham
pick.TextSize = 14
pick.TextXAlignment = Enum.TextXAlignment.Left
pick.TextColor3 = Color3.fromRGB(150, 165, 190)
pick.Text = 'Starter pick'
pick.Parent = panel

local toast = Instance.new('TextLabel')
toast.AnchorPoint = Vector2.new(0.5, 1)
toast.Position = UDim2.new(0.5, 0, 1, -150)
toast.Size = UDim2.fromOffset(560, 34)
toast.BackgroundTransparency = 1
toast.Font = Enum.Font.GothamMedium
toast.TextSize = 20
toast.TextColor3 = Color3.fromRGB(255, 226, 160)
toast.TextTransparency = 1
toast.Text = ''
toast.Parent = gui

local function refresh()
	cores.Text = 'Cores ' .. tostring(player:GetAttribute('BETA_Cores') or 0)
	local pickIndex = player:GetAttribute('BETA_Pick') or 1
	pick.Text = (pickIndex > 0 and Config.picks[pickIndex]) or 'No pick equipped'
end

local function showToast(text)
	toast.Text = text
	toast.TextTransparency = 0
	task.delay(3.2, function()
		if toast.Text == text then
			TweenService:Create(toast, TweenInfo.new(0.9), { TextTransparency = 1 }):Play()
		end
	end)
end

player.AttributeChanged:Connect(function(name)
	if name == 'BETA_Cores' or name == 'BETA_Pick' then
		refresh()
	elseif name == 'BETA_Toast' then
		local text = player:GetAttribute('BETA_Toast')
		if text and text ~= '' then showToast(text) end
	end
end)

refresh()
if player:GetAttribute('BETA_Toast') then showToast(player:GetAttribute('BETA_Toast')) end
