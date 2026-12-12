--!nonstrict
-- StarterPlayerScripts/BetaClient/PlayerMoves
-- Pass 85: sprint on the real Shift key with a phone button, and the owner's board button.
-- The base walk speed is only ever stored and restored, never changed for everyone.

local Players = game:GetService("Players")
local UserInputService = game:GetService("UserInputService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")

-- Pass 131: the numbers live in Config, not here. Walk 18, sprint 26, board 34.
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
local WALK_SPEED = Config.walkSpeed or 18
local SPRINT_SPEED = Config.sprintSpeed or 26

-- Pass 131: the character's own Animate script must carry the owner's R15 clips, or the arms do not swing
-- when the player walks. The default script ships the idle, jump and fall ids already; walk and run are
-- replaced here so all five match the list.
local ANIMATE_IDS = { idle = 507766388, walk = 507777826, run = 507767714, jump = 507765000, fall = 507767968 }

local function fitAnimate(character)
	local animate = character and character:FindFirstChild("Animate")
	if not animate then
		return 0, "no Animate script"
	end
	local set = 0
	for slot, id in pairs(ANIMATE_IDS) do
		local holder = animate:FindFirstChild(slot)
		local clip = holder and holder:FindFirstChildWhichIsA("Animation")
		if clip then
			clip.AnimationId = "rbxassetid://" .. tostring(id)
			set += 1
		end
	end
	return set, "ids set"
end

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

local function apply()
	local hum = humanoid()
	if not hum then
		return
	end
	hum.WalkSpeed = if sprinting then SPRINT_SPEED else WALK_SPEED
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
player.CharacterAdded:Connect(function(character)
	local slots, why = fitAnimate(character)
	print(string.format("[Moves] Animate: %d slots (%s)", slots, why))
	base = nil
	task.wait(0.6)
	local hum = humanoid()
	if hum then
		hum.WalkSpeed = WALK_SPEED
	end
	press(false)
end)

task.defer(function()
	local character = player.Character
	if not character then
		return
	end
	local slots, why = fitAnimate(character)
	print(string.format("[Moves] Animate on first spawn: %d slots (%s)", slots, why))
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
