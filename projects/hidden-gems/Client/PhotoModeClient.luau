--!nonstrict
-- StarterPlayerScripts/BetaClient/PhotoModeClient
-- Pass 66: photo mode. P hides every billboard, find label, card UI, prompt and name tag, and P again
-- brings them back. Every proof picture from now on is taken with this on.
-- Pass 169: P ignores focused text boxes, each hidden Humanoid keeps its own display distance and gets
-- it back, and billboards or prompts that arrive while photo mode is on are hidden too.

local Players = game:GetService("Players")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local on = false
local hidden = {}
local watchConns = {}
local guiWatch = nil
local watchedGui = nil

local function hideOne(d: Instance)
	if hidden[d] then
		return
	end
	if d:IsA("BillboardGui") or d:IsA("ProximityPrompt") then
		local target = d :: any
		if target.Enabled then
			hidden[d] = { kind = "enabled" }
			target.Enabled = false
		end
	elseif d:IsA("Humanoid") and d.DisplayDistanceType ~= Enum.HumanoidDisplayDistanceType.None then
		hidden[d] = { kind = "distance", distance = d.DisplayDistanceType }
		d.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
	end
end

local function hideGui()
	if guiWatch then
		guiWatch:Disconnect()
		guiWatch = nil
	end
	watchedGui = nil
	local gui = player:FindFirstChild("PlayerGui")
	if not gui then
		return
	end
	watchedGui = gui
	for _, g in ipairs(gui:GetChildren()) do
		if g:IsA("ScreenGui") and g.Enabled then
			hidden[g] = { kind = "enabled" }
			g.Enabled = false
		end
	end
	guiWatch = gui.ChildAdded:Connect(function(g)
		if on and g:IsA("ScreenGui") and g.Enabled and not hidden[g] then
			hidden[g] = { kind = "enabled" }
			g.Enabled = false
		end
	end)
end

local function hide() -- hides the current world and watches for new billboards and GUIs while on
	hidden = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		hideOne(d)
	end
	hideGui()
	if #watchConns == 0 then
		table.insert(watchConns, workspace.DescendantAdded:Connect(function(d)
			if on then
				hideOne(d)
			end
		end))
	end
end

local function show()
	for d, record in pairs(hidden) do
		if d.Parent then
			if record.kind == "distance" then
				d.DisplayDistanceType = record.distance
			else
				d.Enabled = true
			end
		end
	end
	hidden = {}
	for _, c in ipairs(watchConns) do
		c:Disconnect()
	end
	table.clear(watchConns)
	if guiWatch then
		guiWatch:Disconnect()
		guiWatch = nil
	end
	watchedGui = nil
end

player.ChildAdded:Connect(function(child)
	if on and child:IsA("PlayerGui") then
		hideGui()
	end
end)

local function toggle()
	local count = 0
	on = not on
	if on then
		hide()
		for _ in pairs(hidden) do
			count += 1
		end
	else
		for _ in pairs(hidden) do
			count += 1
		end
		show()
	end
	print(string.format("[Photo] %s, %d things hidden", on and "on" or "off", count))
end

UserInputService.InputBegan:Connect(function(input, processed)
	if processed or UserInputService:GetFocusedTextBox() ~= nil then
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
