--!nonstrict
-- StarterPlayerScripts/BetaClient/PlayerMoves
-- Pass 85: sprint on the real Shift key with a phone button, and the owner's board button.
-- The base walk speed is only ever stored and restored, never changed for everyone.
-- PASS 308: FEEL-PASS sprint start. On the rising edge of sprint: WalkSpeed 29 held for the first 0.20 s of
-- the 0.25 s burst and eased back to 26 by 0.25 s; the start beat lives in MovePose.BEAT (9), and the FOV +2
-- kick reads `HG_SprintBurst` over 0.25 s. Sprint will not hold when the move is backward relative to the
-- camera: `MoveDirection:Dot(camera.CFrame.LookVector) > -0.2` is required, else walk 18 and `HG_Sprint` false.
-- The same check runs in the phone-stick trigger and every Heartbeat.

local Players = game:GetService("Players")
local UserInputService = game:GetService("UserInputService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")

-- Pass 131: the numbers live in Config, not here. Walk 18, sprint 26, board 34.
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
local WALK_SPEED = Config.walkSpeed or 18
local SPRINT_SPEED = Config.sprintSpeed or 26
local BURST_SPEED = SPRINT_SPEED + 3 -- 26 -> 29
local BURST_TIME = 0.25
local BURST_HOLD = 0.20 -- hold 29 for the first 0.20 s, then ease back to 26 by 0.25 s
local BURST_EASE = BURST_TIME - BURST_HOLD
local BACKWARD_DOT = -0.2

-- Pass 144: the clips moved to Shared/LocomotionSet and the player's own Locomotion module, which owns all
-- five states and turns the character's Animate script off. This file is only the speed: walk 18, sprint 26.

local requested = false -- Shift held or phone stick at its edge
local active = false -- sprint actually applied (requested and not backward)
local burstLeft = 0
local lastSpeed = WALK_SPEED
local lastSprint = false
local lastBurst = 0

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

-- PASS 309: JUMP-AND-CRATER double jump. A second JumpRequest in Freefall, at most two jumps per air trip,
-- 0.2 s debounce, and the horizontal speed is never cut: only Y is written by the fallback. `HG_Jumps` is
-- published on both the character and the player. The state change re-enters Jumping so the jump clip plays.
local DOUBLE_JUMP = {
	maxJumps = 2,
	airDelay = 0.2,
	gravity = 196.2,
}
local jumpsUsed = 0
local lastAirJumpAt = -math.huge
local jumpCharacter = nil
-- PASS 314: A HELD JUMP KEY IS ONE PRESS. Classic controls send JumpRequest again while Space or the
-- jump button stays held. Those repeats spent the double jump in mid-air, so a normal hop reached
-- HG_Jumps 2 and fell far enough to leave a crater. A fresh press is counted once, in InputBegan;
-- JumpRequest may use that fresh press once, so a held key cannot ask for a second jump.
local jumpPressToken = 0
local usedJumpPress = -1
UserInputService.InputBegan:Connect(function(input)
	if input.KeyCode == Enum.KeyCode.Space or input.KeyCode == Enum.KeyCode.ButtonA
		or input.UserInputType == Enum.UserInputType.Touch then
		jumpPressToken += 1
	end
end)

local function setJumps(character)
	if character then
		character:SetAttribute("HG_Jumps", jumpsUsed)
	end
	player:SetAttribute("HG_Jumps", jumpsUsed)
end

local function bindJump(character)
	local hum = character and character:FindFirstChildOfClass("Humanoid")
	if not hum then
		return
	end
	jumpCharacter = character
	jumpsUsed = 0
	lastAirJumpAt = -math.huge
	character:SetAttribute("HG_DoubleJumpAt", 0)
	setJumps(character)
	hum.StateChanged:Connect(function(_old, new)
		if jumpCharacter ~= character then
			return
		end
		if new == Enum.HumanoidStateType.Jumping then
			-- Count the state, not the key: a phone jump or a scripted jump counts too. The max keeps an
			-- air jump at 2 after its own ChangeState(Jumping).
			jumpsUsed = math.max(jumpsUsed, 1)
			setJumps(character)
		elseif new == Enum.HumanoidStateType.Freefall then
			-- Walking off a ledge skips Jumping; it spends the ground jump, so only one air jump remains.
			jumpsUsed = math.max(jumpsUsed, 1)
			setJumps(character)
		elseif new == Enum.HumanoidStateType.Landed or new == Enum.HumanoidStateType.Running then
			jumpsUsed = 0
			lastAirJumpAt = -math.huge
			character:SetAttribute("HG_DoubleJumpAt", 0)
			setJumps(character)
		end
	end)
end

UserInputService.JumpRequest:Connect(function()
	local character = player.Character
	local hum = character and character:FindFirstChildOfClass("Humanoid")
	if not (character and hum) then
		return
	end
	if jumpCharacter ~= character then
		bindJump(character)
	end
	if hum:GetState() ~= Enum.HumanoidStateType.Freefall then
		usedJumpPress = jumpPressToken
		return
	end
	if jumpPressToken == usedJumpPress then
		return
	end
	if jumpsUsed >= DOUBLE_JUMP.maxJumps then
		return
	end
	local now = os.clock()
	if now - lastAirJumpAt <= DOUBLE_JUMP.airDelay then
		return
	end
	lastAirJumpAt = now
	usedJumpPress = jumpPressToken
	jumpsUsed = math.max(jumpsUsed, 1) + 1
	setJumps(character)
	-- PASS 316: only the second jump stamps the tuck time. MovePoseRunner reads this to play the 0.20 s tuck.
	character:SetAttribute("HG_DoubleJumpAt", now)
	local root = character:FindFirstChild("HumanoidRootPart")
	local velocity = if root then root.AssemblyLinearVelocity else Vector3.zero
	hum:ChangeState(Enum.HumanoidStateType.Jumping)
	if root then
		local jumpY = if hum.UseJumpPower then hum.JumpPower
			else math.sqrt(2 * DOUBLE_JUMP.gravity * hum.JumpHeight)
		-- The fallback writes Y only: horizontal speed before the jump is kept exactly.
		root.AssemblyLinearVelocity = Vector3.new(velocity.X, jumpY, velocity.Z)
	end
end)

player.CharacterAdded:Connect(function(character)
	bindJump(character)
end)
if player.Character then
	bindJump(player.Character)
end

-- PASS 308: the no-backward-sprint check from plans/FEEL-PASS.md.
local function sprintAllowed(hum)
	local camera = workspace.CurrentCamera
	if not camera then
		return true
	end
	return hum.MoveDirection:Dot(camera.CFrame.LookVector) > BACKWARD_DOT
end

local function burstSpeed(left)
	if left > BURST_EASE then
		return BURST_SPEED
	end
	local k = math.clamp((BURST_EASE - left) / BURST_EASE, 0, 1)
	local smooth = k * k * (3 - 2 * k)
	return BURST_SPEED + (SPRINT_SPEED - BURST_SPEED) * smooth
end

local function writeAttributes(hum, speed)
	if lastSprint ~= active then
		lastSprint = active
		player:SetAttribute("HG_Sprint", active)
	end
	if lastSpeed ~= speed then
		lastSpeed = speed
		player:SetAttribute("HG_MoveWalkSpeed", speed)
	end
	local burst = if burstLeft > 0 then burstLeft / BURST_TIME else 0
	if math.abs(lastBurst - burst) > 0.001 or (burst == 0 and lastBurst ~= 0) then
		lastBurst = burst
		player:SetAttribute("HG_SprintBurst", burst)
	end
	if hum.WalkSpeed ~= speed then
		hum.WalkSpeed = speed
	end
end

local function stepSprint(dt)
	local hum = humanoid()
	if not hum then
		return
	end
	local allowed = sprintAllowed(hum)
	local want = requested and allowed
	if want and not active then
		active = true
		burstLeft = BURST_TIME
	elseif not want and active then
		active = false
		burstLeft = 0
	end
	local speed = WALK_SPEED
	if active then
		if burstLeft > 0 then
			burstLeft = math.max(0, burstLeft - (dt or 0))
			speed = burstSpeed(burstLeft)
		else
			speed = SPRINT_SPEED
		end
	else
		burstLeft = 0
	end
	writeAttributes(hum, speed)
end

local function press(on)
	requested = on
	if not on then
		active = false
		burstLeft = 0
	end
	stepSprint(0)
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
local function resetSpawn()
	requested = false
	active = false
	burstLeft = 0
	lastSpeed = 0
	lastSprint = not false
	lastBurst = -1
	local hum = humanoid()
	if hum then
		writeAttributes(hum, WALK_SPEED)
	end
end
player.CharacterAdded:Connect(function()
	task.wait(0.6)
	resetSpawn()
end)
if player.Character then
	resetSpawn()
end

-- Pass 90: no SPRINT button, no BOARD button. On a phone the stick held at its edge for 0.4 s sprints,
-- and it stops when the stick comes back. On a computer Shift still sprints. The board lives in the bag.
local EDGE = 0.9
local RELEASE = 0.4
local HOLD = 0.4
local touchHeld = 0
RunService.Heartbeat:Connect(function(dt)
	local hum = humanoid()
	if not hum then
		return
	end
	if UserInputService.TouchEnabled then
		if hum.MoveDirection.Magnitude >= EDGE then
			touchHeld = touchHeld + dt
			if touchHeld >= HOLD and not requested and sprintAllowed(hum) then
				press(true)
			end
		else
			touchHeld = 0
			if requested and hum.MoveDirection.Magnitude <= RELEASE then
				press(false)
			end
		end
	end
	stepSprint(dt)
end)

print("[Moves] sprint on Shift or the stick at its edge, board in the bag, no buttons on the game view")
