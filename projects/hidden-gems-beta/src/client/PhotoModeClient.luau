--!nonstrict
-- StarterPlayerScripts/BetaClient/PhotoModeClient
-- Pass 66: photo mode. P hides every billboard, find label, card UI, prompt and name tag, and P again
-- brings them back. Every proof picture from now on is taken with this on.

local Players = game:GetService("Players")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local on = false
local hidden = {}

local function hide()
	hidden = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BillboardGui") or d:IsA("ProximityPrompt") then
			if d.Enabled then
				d.Enabled = false
				table.insert(hidden, d)
			end
		elseif d:IsA("Humanoid") and d.DisplayDistanceType ~= Enum.HumanoidDisplayDistanceType.None then
			d.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
			table.insert(hidden, d)
		end
	end
	local gui = player:FindFirstChild("PlayerGui")
	if gui then
		for _, g in ipairs(gui:GetChildren()) do
			if g:IsA("ScreenGui") and g.Enabled then
				g.Enabled = false
				table.insert(hidden, g)
			end
		end
	end
end

local function show()
	for _, d in ipairs(hidden) do
		if d.Parent then
			if d:IsA("Humanoid") then
				d.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.Viewer
			else
				d.Enabled = true
			end
		end
	end
	hidden = {}
end

local function toggle()
	on = not on
	if on then
		hide()
	else
		show()
	end
	print(string.format("[Photo] %s, %d things hidden", on and "on" or "off", #hidden))
end

UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.KeyCode == Enum.KeyCode.P then
		toggle()
	end
end)

_G.HG_PHOTO = function(v)
	if v == nil then
		toggle()
	elseif v and not on then
		toggle()
	elseif (not v) and on then
		toggle()
	end
	return on
end

print("[Photo] ready: P hides billboards, prompts, name tags and the HUD")
