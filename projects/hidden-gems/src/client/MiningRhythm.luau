--!strict
-- v55 mining rhythm HUD. The server owns the chain and the reward; this module turns the
-- replicated MineChain attribute into a compact ring of nine pips that pulses with every
-- kept swing. It sits in the lower centre, below the gem reveal and above the quest rail,
-- so the player feels the rhythm while looking at the seam without covering the HUD.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining"))

local MiningRhythm = {}

local GOLD = Color3.fromRGB(255, 214, 110)
local CYAN = Color3.fromRGB(80, 225, 245)
local MUTED = Color3.fromRGB(95, 118, 132)
local PANEL = Color3.fromRGB(8, 13, 21)

local gui = Instance.new("ScreenGui")
gui.Name = "HiddenGemsMiningRhythm"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.DisplayOrder = 27
gui.Parent = playerGui

local frame = Instance.new("Frame")
frame.Name = "Resonance"
frame.AnchorPoint = Vector2.new(0.5, 0.5)
frame.Position = UDim2.fromScale(0.5, 0.6)
frame.Size = UDim2.fromOffset(238, 58)
frame.BackgroundColor3 = PANEL
frame.BackgroundTransparency = 1
frame.BorderSizePixel = 0
frame.Visible = false
frame.Parent = gui

local corner = Instance.new("UICorner")
corner.CornerRadius = UDim.new(0, 12)
corner.Parent = frame

local stroke = Instance.new("UIStroke")
stroke.Color = GOLD
stroke.Thickness = 1
stroke.Transparency = 1
stroke.Parent = frame

local kicker = Instance.new("TextLabel")
kicker.BackgroundTransparency = 1
kicker.Position = UDim2.fromOffset(14, 7)
kicker.Size = UDim2.new(1, -28, 0, 12)
kicker.Font = Enum.Font.GothamBold
kicker.Text = "RESONANCE"
kicker.TextColor3 = GOLD
kicker.TextSize = 8
kicker.TextXAlignment = Enum.TextXAlignment.Left
kicker.Parent = frame

local chainLabel = Instance.new("TextLabel")
chainLabel.BackgroundTransparency = 1
chainLabel.AnchorPoint = Vector2.new(1, 0)
chainLabel.Position = UDim2.new(1, -14, 0, 5)
chainLabel.Size = UDim2.fromOffset(90, 16)
chainLabel.Font = Enum.Font.GothamBold
chainLabel.Text = "x1"
chainLabel.TextColor3 = GOLD
chainLabel.TextSize = 11
chainLabel.TextXAlignment = Enum.TextXAlignment.Right
chainLabel.Parent = frame

local pips: { Frame } = {}
for index = 1, 9 do
	local pip = Instance.new("Frame")
	pip.Name = "Pip_" .. index
	pip.AnchorPoint = Vector2.new(0.5, 0.5)
	pip.Position = UDim2.fromOffset(27 + (index - 1) * 23, 34)
	pip.Size = UDim2.fromOffset(15, 5)
	pip.BackgroundColor3 = MUTED
	pip.BackgroundTransparency = 0.25
	pip.BorderSizePixel = 0
	pip.Parent = frame
	local pipCorner = Instance.new("UICorner")
	pipCorner.CornerRadius = UDim.new(1, 0)
	pipCorner.Parent = pip
	table.insert(pips, pip)
end

local bonus = Instance.new("TextLabel")
bonus.BackgroundTransparency = 1
bonus.Position = UDim2.fromOffset(14, 44)
bonus.Size = UDim2.new(1, -28, 0, 10)
bonus.Font = Enum.Font.Gotham
bonus.Text = "keep the pick moving"
bonus.TextColor3 = MUTED
bonus.TextSize = 8
bonus.TextXAlignment = Enum.TextXAlignment.Left
bonus.Parent = frame

local lastChain = -1
local hideToken = 0

local function render(chain: number)
	chain = math.clamp(math.floor(chain), 0, 9)
	if chain == lastChain then
		return
	end
	lastChain = chain
	if chain <= 0 then
		hideToken += 1
		local token = hideToken
		TweenService:Create(frame, TweenInfo.new(0.25), {
			BackgroundTransparency = 1,
		}):Play()
		TweenService:Create(stroke, TweenInfo.new(0.25), { Transparency = 1 }):Play()
		task.delay(0.3, function()
			if token == hideToken and lastChain <= 0 then
				frame.Visible = false
			end
		end)
		return
	end
	hideToken += 1
	frame.Visible = true
	frame.BackgroundTransparency = 0.08
	stroke.Transparency = 0.28
	local hot = chain >= 6
	stroke.Color = if hot then CYAN else GOLD
	chainLabel.Text = string.format("x%d  ·  +%d%%", chain, math.floor((Mining.chain_bonus(chain) - 1) * 100 + 0.5))
	chainLabel.TextColor3 = if hot then CYAN else GOLD
	bonus.Text = if chain >= 8 then "PERFECT RHYTHM  ·  the seam is singing" elseif chain >= 4 then "the vein is answering" else "keep the pick moving"
	bonus.TextColor3 = if hot then CYAN else MUTED
	for index, pip in pips do
		local active = index <= chain
		pip.BackgroundColor3 = if active then (if hot then CYAN else GOLD) else MUTED
		pip.BackgroundTransparency = if active then 0 else 0.4
		if active then
			pip.Size = UDim2.fromOffset(15, 8)
			TweenService:Create(pip, TweenInfo.new(0.16, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {
				Size = UDim2.fromOffset(15, 5),
			}):Play()
		else
			pip.Size = UDim2.fromOffset(15, 5)
		end
	end
	-- A small camera-safe pulse on the whole card, strongest on the perfect beats.
	local pulse = if chain >= 8 then 1.05 elseif chain >= 4 then 1.03 else 1.015
	frame.Size = UDim2.fromOffset(238, 58)
	TweenService:Create(frame, TweenInfo.new(0.12, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Size = UDim2.fromOffset(238 * pulse, 58 * pulse),
	}):Play()
	task.delay(0.13, function()
		if lastChain == chain then
			TweenService:Create(frame, TweenInfo.new(0.18), { Size = UDim2.fromOffset(238, 58) }):Play()
		end
	end)
end

function MiningRhythm.start()
	local initial = player:GetAttribute("MineChain")
	render(if typeof(initial) == "number" then initial else 0)
	player:GetAttributeChangedSignal("MineChain"):Connect(function()
		local value = player:GetAttribute("MineChain")
		render(if typeof(value) == "number" then value else 0)
	end)
end

return MiningRhythm
