--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/UltimateBar  [LocalScript]
-- Pass 148: the one bar every girl's ultimate shows. It reads the server's numbers only (HG_Ult* on the
-- player) and never decides a charge. A tap on the bar, or the V key, asks the server to fire; the server
-- answers with `HG_Ultimate`, and that plays the one shared cinematic.
--
-- Width and text follow `docs/UI-CONTRACT.md` (`Ultimate.SHOW`): 296 px, 44 px, BuilderSansBold 12 px.
-- The bar sits above the bottom bar, on the left, out of the bag's way.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local Ultimate = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Ultimate"))
local Cinema = require(script.Parent:WaitForChild("UltimateCinema"))
local Roots = require(script.Parent:WaitForChild("VerdantRoots"))
local GaleWind = require(script.Parent:WaitForChild("GaleWind"))
local RadiantRing = require(script.Parent:WaitForChild("RadiantRing"))

local gui = Instance.new("ScreenGui")
gui.Name = "HG_Ultimate"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = false
gui.DisplayOrder = 5
gui.Parent = playerGui

local panel = Instance.new("Frame")
panel.Name = "HG_UltBar"
panel.Size = UDim2.fromOffset(Ultimate.SHOW.width, Ultimate.SHOW.height)
-- Round 16: draw in the safe area below the wallet bar so the ultimate bar never overlaps HG_Hud.Bar.
panel.Position = UDim2.new(0, 12, 0, 96)
panel.BackgroundColor3 = Color3.fromRGB(16, 18, 24)
panel.BackgroundTransparency = 0.15
panel.BorderSizePixel = 0
panel.Parent = gui

local corner = Instance.new("UICorner")
corner.CornerRadius = UDim.new(0, 10)
corner.Parent = panel

local fill = Instance.new("Frame")
fill.Name = "Fill"
fill.Size = UDim2.new(0, 0, 1, 0)
fill.BackgroundColor3 = Color3.fromRGB(196, 168, 108)
fill.BorderSizePixel = 0
fill.Parent = panel

local fillCorner = Instance.new("UICorner")
fillCorner.CornerRadius = UDim.new(0, 10)
fillCorner.Parent = fill

local label = Instance.new("TextLabel")
label.Name = "Label"
label.BackgroundTransparency = 1
label.Size = UDim2.new(1, -16, 1, 0)
label.Position = UDim2.fromOffset(8, 0)
label.Font = Enum.Font.BuilderSansBold
label.TextSize = Ultimate.SHOW.text
label.TextXAlignment = Enum.TextXAlignment.Left
label.TextColor3 = Color3.fromRGB(240, 236, 226)
label.Text = "FINAL 0%"
label.Parent = panel

local press = Instance.new("TextButton")
press.Name = "Press"
press.BackgroundTransparency = 1
press.Size = UDim2.fromScale(1, 1)
press.Text = ""
press.Parent = panel

local function familyColour(family: string): Color3
	local families = { Ember = Color3.fromRGB(168, 84, 58), Tide = Color3.fromRGB(74, 108, 122),
		Verdant = Color3.fromRGB(96, 124, 78), Gale = Color3.fromRGB(142, 140, 124),
		Umbra = Color3.fromRGB(84, 70, 100), Radiant = Color3.fromRGB(196, 168, 108) }
	return families[family] or Color3.fromRGB(196, 168, 108)
end

-- Pass 169: cache the last drawn values so the 0.2 s tick only writes when the share, family, text or
-- ready colour changes.
local OUTCOME_HOLD = 3.0
local outcomeText = nil
local outcomeUntil = 0
local lastShare = nil
local lastFamily = nil
local lastText = nil
local lastReady = nil
local function finiteNumber(value, fallback)
	if type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge then
		return value
	end
	return fallback
end

local function draw()
	local charge = finiteNumber(tonumber(player:GetAttribute("HG_UltCharge")), 0)
	local readyAt = finiteNumber(tonumber(player:GetAttribute("HG_UltReadyAt")), 0)
	local family = tostring(player:GetAttribute("HG_UltFamily") or "Ember")
	local share = Ultimate.share(charge)
	if share ~= lastShare then
		lastShare = share
		fill.Size = UDim2.new(share, 0, 1, 0)
	end
	if family ~= lastFamily then
		lastFamily = family
		fill.BackgroundColor3 = familyColour(family)
	end
	local text = Ultimate.label(charge, os.clock(), readyAt, family)
	local now = os.clock()
	-- World pass 8 round 1: the finished outcome stays on the bar for 3 s, then the bar label returns.
	if outcomeText and now < outcomeUntil then
		text = outcomeText
	elseif outcomeText then
		outcomeText = nil
	end
	if text ~= lastText then
		lastText = text
		label.Text = text
	end
	local ready = share >= 1
	if ready ~= lastReady then
		lastReady = ready
		label.TextColor3 = if ready then Color3.fromRGB(255, 246, 214) else Color3.fromRGB(240, 236, 226)
	end
end

local function fire()
	if Cinema.playing() then
		return
	end
	local remote = ReplicatedStorage:FindFirstChild("HG_UltimateFire")
	if remote and remote:IsA("RemoteEvent") then
		remote:FireServer()
	end
end

press.Activated:Connect(fire)
UserInputService.InputBegan:Connect(function(input, processed)
	if processed or UserInputService:GetFocusedTextBox() ~= nil then
		return
	end
	if input.KeyCode == Enum.KeyCode.V and not Cinema.playing() then
		fire()
	end
end)

for _, name in ipairs({ "HG_UltCharge", "HG_UltReadyAt", "HG_UltFamily", "HG_UltGirl" }) do
	player:GetAttributeChangedSignal(name):Connect(draw)
end

local remote = ReplicatedStorage:WaitForChild("HG_Ultimate", 20)
if remote and remote:IsA("RemoteEvent") then
	remote.OnClientEvent:Connect(function(payload)
		if type(payload) ~= "table" then
			return
		end
		if payload.family == "Verdant" then
			Roots.play(payload)
		elseif payload.family == "Gale" then
			GaleWind.play(payload)
		elseif payload.family == "Radiant" then
			RadiantRing.play(payload)
		end
		Cinema.play({
			seconds = finiteNumber(tonumber(payload.seconds), Ultimate.CINEMATIC),
			name = payload.name,
			family = payload.family,
			done = function()
				-- the box that says what the final did, one short line, the same font as the talk box
				outcomeText = tostring(payload.outcome or payload.name or "")
				outcomeUntil = os.clock() + OUTCOME_HOLD
				label.Text = outcomeText
				lastText = nil
				draw()
			end,
		})
	end)
end

task.spawn(function()
	while true do
		draw()
		task.wait(0.2)
	end
end)

draw()
