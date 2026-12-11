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

-- Pass 90: no SPRINT button, no BOARD button. On a phone the stick held at its edge for 0.4 s sprints,
-- and it stops when the stick comes back. On a computer Shift still sprints. The board lives in the bag.
local RunService = game:GetService("RunService")
local EDGE = 0.9
local RELEASE = 0.4
local HOLD = 0.4
if UserInputService.TouchEnabled then
	local held = 0
	RunService.Heartbeat:Connect(function(dt)
		local hum = humanoid()
		if not hum then
			return
		end
		if hum.MoveDirection.Magnitude >= EDGE then
			held = held + dt
			if held >= HOLD and not sprinting then
				press(true)
			end
		else
			held = 0
			if sprinting and hum.MoveDirection.Magnitude <= RELEASE then
				press(false)
			end
		end
	end)
end

print("[Moves] sprint on Shift or the stick at its edge, board in the bag, no buttons on the game view")
