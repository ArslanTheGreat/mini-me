--!nonstrict
-- StarterPlayerScripts/BetaClient/PlayerMoves
-- Pass 85: sprint on the real Shift key with a phone button, and the owner's board button.
-- The base walk speed is only ever stored and restored, never changed for everyone.
-- PASS 308 / PLAY R2: FEEL-PASS sprint start. The start beat is the lean in MovePose.BEAT (9) and the
-- FOV +2 kick that reads `HG_SprintBurst` over 0.25 s; the speed stays 26 (the old WalkSpeed 29 burst
-- overshot the 25.5 / 26 lock in Play and is gone). Sprint will not hold when the move is backward
-- relative to the camera: `MoveDirection:Dot(camera.CFrame.LookVector) > -0.2` is required, else walk 18
-- and `HG_Sprint` false.
-- The same check runs in the phone-stick trigger and every Heartbeat.
-- PASS 333: STAMINA. 8.0 s of sprint drains the bar; at empty the player walks 18 until the bar is
-- full. A 0.6 s pause with no sprint starts a 6.0 s refill. Walk 18, sprint 26 and the burst are
-- unchanged. The value lives in Shared/SprintStamina and the bar is its own client/SprintBar script.
-- PASS 334: ITEM 5. The one caller of Shared/Parkour. Climb starts on forward into a valid wall, takes
-- over movement for 0.60 s climb plus 0.25 s mantle and drains 1.25x sprint stamina; releasing forward or
-- pressing jump ends it. Crouch (3.2 studs tall, 10 studs/s, 0.5x stamina) and prone (1.0 stud tall, 6
-- studs/s, 0.75x) are requested with the client attribute `HG_StanceRequest` = "stand" | "crouch" | "prone"
-- (or `_G.HG_stance(name)`); the current stance is published on `HG_Stance`. On desktop C cycles
-- stand -> crouch -> prone -> stand when no text box is focused; there is no new HUD button and climb has no
-- key. Walk 18, sprint 26, the turn, the camera, the wind and the stamina numbers are unchanged, and the body
-- rig is not touched.
-- PASS 335: ITEM 8. Vault uses the same jump press and forward hold. The probe checks a 2.0 to 4.0 stud
-- obstacle with a flat top, clear air above and a floor behind. A valid vault cancels the default jump and
-- runs 0.45 s under Parkour; a rejected one leaves the normal jump untouched. One `Parkour.step` call.

local Players = game:GetService("Players")
local UserInputService = game:GetService("UserInputService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")

-- Pass 131: the numbers live in Config, not here. Walk 18, sprint 26, board 34.
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
local SprintStamina = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("SprintStamina"))
local Parkour = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Parkour"))

local WALK_SPEED = Config.walkSpeed or 18
local SPRINT_SPEED = Config.sprintSpeed or 26
local BURST_SPEED = SPRINT_SPEED -- Play R2: no 29 burst; the start effect is lean and FOV only
local BURST_TIME = 0.25
local BURST_HOLD = 0.20 -- beat window for HG_SprintBurst; speed stays 26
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
local stamina = SprintStamina.new()
local lastStamina = -1
local lastStaminaSeconds = -1
local lastStaminaExhausted = nil
local lastStaminaSprinting = nil

-- ITEM 5: one Parkour state per character, one climb movement context, and one jump edge. Parkour.luau is
-- rules only; this file is its only caller and the only writer of WalkSpeed and the stance attributes.
local parkour = Parkour.new()
local parkourClimb = nil
local parkourVault = nil
local slideHeld = false
local rollHeld = false
local parkourDash = false
local boostHeld = false
local parkourJump = false
local parkourFallSpeed = 0
local lastVaultObstacle = nil
local lastStance = nil
local lastStanceHeight = nil
local lastStanceSpeed = nil
local lastStanceStamina = nil
local lastClimb = nil
local lastClimbPhase = nil
local lastClimbTop = nil
local lastParkourMode = nil
local lastVault = nil
local lastVaultHeight = nil
local lastVaultSpeed = nil
local lastSlide = nil
local lastSlideHeight = nil
local lastRoll = nil
local lastDash = nil
local lastWallRun = nil
local lastBoost = nil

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
local jumpConn = nil
-- Gale - Long Wind gives one extra air jump inside its 6.0 s window; walk 18 and sprint 26 stay unchanged.
local galeJumpUsed = false
local lastGaleUntil = 0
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
	if jumpConn and jumpConn.Disconnect then jumpConn:Disconnect() end; jumpConn = nil
	jumpCharacter = character
	jumpsUsed = 0
	lastAirJumpAt = -math.huge
	galeJumpUsed = false
	lastGaleUntil = 0
	player:SetAttribute("HG_GaleJumpUsed", false)
	character:SetAttribute("HG_DoubleJumpAt", 0)
	setJumps(character)
	jumpConn = hum.StateChanged:Connect(function(_old, new)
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

-- ITEM 8: shared input and ground checks, and the vault probe. The probe returns plain numbers and two
-- flags only: distance to the front face, height above the feet, clear air above the top, flat top and
-- floor behind. It never reads the rig, HipHeight or any body part, and it never writes the world.
local function forwardHeld(hum)
	return hum.MoveDirection.Magnitude > 0.1
		or UserInputService:IsKeyDown(Enum.KeyCode.W) or UserInputService:IsKeyDown(Enum.KeyCode.Up)
end

local function isGrounded(hum)
	local state = hum:GetState()
	return state ~= Enum.HumanoidStateType.Freefall and state ~= Enum.HumanoidStateType.Jumping
		and state ~= Enum.HumanoidStateType.Dead and state ~= Enum.HumanoidStateType.Climbing
		and state ~= Enum.HumanoidStateType.Swimming and state ~= Enum.HumanoidStateType.Seated
		and state ~= Enum.HumanoidStateType.PlatformStanding and state ~= Enum.HumanoidStateType.Physics
		and state ~= Enum.HumanoidStateType.FallingDown
end

-- Pass 169: one cached RaycastParams per character for the vault and climb probes.
local probeParams: RaycastParams? = nil
local probeParamsChar: Model? = nil
local wallProbeCache = nil
local wallProbeAt = 0

local function paramsFor(character: Model): RaycastParams
	if probeParams and probeParamsChar == character then
		return probeParams
	end
	probeParamsChar = character
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { character }
	params.RespectCanCollide = true
	probeParams = params
	return params
end

local function probeVault(hum, root, character)
	local V = Parkour.CFG.vault
	local pos = root.Position; if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then return nil end
	local move = hum.MoveDirection
	local mx = move.X; local mz = move.Z; if mx ~= mx or mz ~= mz or math.abs(mx) == math.huge or math.abs(mz) == math.huge then mx, mz = 0, 0 end; local flat = Vector3.new(mx, 0, mz)
	local dir
	if flat.Magnitude > 0.1 then
		dir = flat.Unit
	else
		local look = root.CFrame.LookVector
		if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then return nil end
		flat = Vector3.new(look.X, 0, look.Z)
		if flat.Magnitude ~= flat.Magnitude or flat.Magnitude < 0.01 then
			return nil
		end
		dir = flat.Unit
	end
	local params = paramsFor(character)
	local floor = workspace:Raycast(root.Position, Vector3.new(0, -30, 0), params)
	local feetY = if floor then floor.Position.Y else root.Position.Y - 3.0
	-- The front ray sits low enough to see a 2.0 stud obstacle and reaches the same 5.0 stud reach as the rule.
	local frontOrigin = Vector3.new(root.Position.X, feetY + 0.8, root.Position.Z)
	local front = workspace:Raycast(frontOrigin, dir * (V.reach + 0.1), params)
	if not front or dir:Dot(front.Normal) > -0.05 then
		return nil
	end
	local flatDelta = Vector3.new(front.Position.X - root.Position.X, 0, front.Position.Z - root.Position.Z)
	local distance = flatDelta.Magnitude
	if distance > V.reach then
		return nil
	end
	-- Top probe just inside the hit face. A flat top has an upward normal; a slope or a stacked blocker fails.
	local insideX = front.Position.X + dir.X * 0.2
	local insideZ = front.Position.Z + dir.Z * 0.2
	local topOrigin = Vector3.new(insideX, feetY + V.rise + 2.0, insideZ)
	local topHit = workspace:Raycast(topOrigin, Vector3.new(0, -(V.rise + 4.0), 0), params)
	if not topHit then
		return nil
	end
	local topY = topHit.Position.Y
	local height = topY - feetY
	local flatTop = topHit.Normal.Y >= 0.95
	-- Free air above the top, measured from just above the surface so the surface itself is not a hit.
	local clearHit = workspace:Raycast(Vector3.new(topHit.Position.X, topY + 0.05, topHit.Position.Z),
		Vector3.new(0, V.clear + 0.5, 0), params)
	local clear = if clearHit then math.max(0, clearHit.Distance + 0.05) else V.clear + 1.0
	-- Floor behind: the landing probe sits V.forward studs ahead, near the feet level. A pit hits nothing; a
	-- taller wall behind hits its top far above the feet, so both fail and the normal jump happens instead.
	local behindOrigin = Vector3.new(root.Position.X + dir.X * V.forward, feetY + V.rise + 1.0,
		root.Position.Z + dir.Z * V.forward)
	local behind = workspace:Raycast(behindOrigin, Vector3.new(0, -(V.rise + 4.0), 0), params)
	local floorBehind = behind ~= nil and behind.Normal.Y >= 0.95
		and math.abs(behind.Position.Y - feetY) <= 0.75
	return {
		distance = distance,
		height = height,
		clear = clear,
		flat = flatTop,
		floorBehind = floorBehind,
		topY = topY,
		dir = { x = dir.X, z = dir.Z },
	}
end

UserInputService.JumpRequest:Connect(function()
	parkourJump = true
	local character = player.Character
	local hum = character and character:FindFirstChildOfClass("Humanoid")
	if not (character and hum) then
		parkourJump = false
		return
	end
	if type(hum.Health) ~= "number" or hum.Health ~= hum.Health or hum.Health <= 0 or hum.Sit == true or hum.PlatformStand == true then parkourJump = false; return end
	if type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then parkourJump = false; return end
	if jumpCharacter ~= character then
		bindJump(character)
	end
	-- ITEM 8: a valid vault consumes this jump press and cancels the default jump. With no obstacle, a blocked
	-- top or no floor behind the guard is false, hum.Jump is untouched and the normal jump happens.
	if parkour.mode == "ground" and isGrounded(hum) and forwardHeld(hum) then
		local root = character:FindFirstChild("HumanoidRootPart")
		local obstacle = root and probeVault(hum, root, character)
		if obstacle and Parkour.canVault(obstacle) and (parkour.cooldown.vault or 0) <= 0 then
			hum.Jump = false
			local state = hum:GetState()
			if state == Enum.HumanoidStateType.Jumping or state == Enum.HumanoidStateType.Freefall then
				hum:ChangeState(Enum.HumanoidStateType.Running)
			end
		end
	end
	if hum:GetState() ~= Enum.HumanoidStateType.Freefall then
		usedJumpPress = jumpPressToken
		return
	end
	if jumpPressToken == usedJumpPress then
		return
	end
	usedJumpPress = jumpPressToken
	local now = os.clock()
	local galeUntil = tonumber(player:GetAttribute("HG_GaleUntil")) or 0; if galeUntil ~= galeUntil or math.abs(galeUntil) == math.huge then galeUntil = 0 end
	if galeUntil ~= lastGaleUntil then
		lastGaleUntil = galeUntil
		galeJumpUsed = false
	end
	local galeExtra = now < galeUntil and not galeJumpUsed and jumpsUsed >= DOUBLE_JUMP.maxJumps
	if jumpsUsed >= DOUBLE_JUMP.maxJumps and not galeExtra then
		return
	end
	if now - lastAirJumpAt <= DOUBLE_JUMP.airDelay then
		return
	end
	lastAirJumpAt = now
	usedJumpPress = jumpPressToken
	if galeExtra then
		galeJumpUsed = true
		player:SetAttribute("HG_GaleJumpUsed", true)
	end
	jumpsUsed = math.max(jumpsUsed, 1) + 1
	setJumps(character)
	-- PASS 316: only the second jump stamps the tuck time. MovePoseRunner reads this to play the 0.20 s tuck.
	character:SetAttribute("HG_DoubleJumpAt", now)
	local root = character:FindFirstChild("HumanoidRootPart")
	local velocity = if root then root.AssemblyLinearVelocity else Vector3.zero
	local vx = velocity.X; local vz = velocity.Z; if vx ~= vx or math.abs(vx) == math.huge then vx = 0 end; if vz ~= vz or math.abs(vz) == math.huge then vz = 0 end
	hum:ChangeState(Enum.HumanoidStateType.Jumping)
	if root then
		local jumpY = if hum.UseJumpPower then tonumber(hum.JumpPower) or 50 else math.sqrt(2 * DOUBLE_JUMP.gravity * (tonumber(hum.JumpHeight) or 7.2))
		if type(jumpY) ~= "number" or jumpY ~= jumpY or math.abs(jumpY) == math.huge or jumpY <= 0 then jumpY = 50 end
		-- The fallback writes Y only: horizontal speed before the jump is kept exactly.
		root.AssemblyLinearVelocity = Vector3.new(vx, jumpY, vz)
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
	local look = camera.CFrame.LookVector
	if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then return true end; local flat = Vector3.new(look.X, 0, look.Z)
	if flat.Magnitude ~= flat.Magnitude or flat.Magnitude < 0.001 then
		return true
	end
	local move = hum.MoveDirection; if move.X ~= move.X or move.Z ~= move.Z or math.abs(move.X) == math.huge or math.abs(move.Z) == math.huge then return true end; return move:Dot(flat.Unit) > BACKWARD_DOT
end

local function burstSpeed(left)
	if left > BURST_EASE then
		return BURST_SPEED
	end
	local k = math.clamp((BURST_EASE - left) / BURST_EASE, 0, 1)
	local smooth = k * k * (3 - 2 * k)
	return BURST_SPEED + (SPRINT_SPEED - BURST_SPEED) * smooth
end

local function writeStamina()
	local value = math.floor(stamina.value * 1000 + 0.5) / 1000
	if lastStamina ~= value then
		lastStamina = value
		player:SetAttribute("HG_Stamina", value)
	end
	local seconds = math.floor(SprintStamina.seconds(stamina) * 10 + 0.5) / 10
	if lastStaminaSeconds ~= seconds then
		lastStaminaSeconds = seconds
		player:SetAttribute("HG_StaminaSeconds", seconds)
	end
	if lastStaminaExhausted ~= stamina.exhausted then
		lastStaminaExhausted = stamina.exhausted
		player:SetAttribute("HG_StaminaExhausted", stamina.exhausted)
	end
	if lastStaminaSprinting ~= stamina.sprinting then
		lastStaminaSprinting = stamina.sprinting
		player:SetAttribute("HG_StaminaSprinting", stamina.sprinting)
	end
end

local function writeAttributes(hum, speed)
	writeStamina()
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

-- ITEM 5: the wall probe for climb. It returns plain numbers only, so Parkour can stay rules-only. The ray
-- runs forward from chest height at most `reach` 3.0 studs; the top is the hit part's box top above the feet.
local function probeClimbWall(hum, root, character)
	local pos = root.Position; if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then return nil end
	local move = hum.MoveDirection
	local mx = move.X; local mz = move.Z; if mx ~= mx or mz ~= mz or math.abs(mx) == math.huge or math.abs(mz) == math.huge then mx, mz = 0, 0 end; local flat = Vector3.new(mx, 0, mz)
	local moveScale = math.max(math.abs(mx), math.abs(mz)); if moveScale > 0 then flat = Vector3.new(mx / moveScale, 0, mz / moveScale) end
	local dir
	if flat.Magnitude > 0.1 then
		dir = flat.Unit
	else
		local look = root.CFrame.LookVector
		if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then return nil end
		flat = Vector3.new(look.X, 0, look.Z)
		local lookScale = math.max(math.abs(look.X), math.abs(look.Z)); if lookScale > 0 then flat = Vector3.new(look.X / lookScale, 0, look.Z / lookScale) end
		if flat.Magnitude ~= flat.Magnitude or flat.Magnitude < 0.01 then
			return nil
		end
		dir = flat.Unit
	end
	local reach = Parkour.CFG.climb.reach
	local params = paramsFor(character)
	local origin = root.Position + Vector3.new(0, 0.4, 0)
	local hit = workspace:Raycast(origin, dir * (reach + 0.1), params)
	if not hit then
		return nil
	end
	local hp, hn = hit.Position, hit.Normal
	if hp.X ~= hp.X or hp.Y ~= hp.Y or hp.Z ~= hp.Z or math.abs(hp.X) == math.huge or math.abs(hp.Y) == math.huge or math.abs(hp.Z) == math.huge or hn.X ~= hn.X or hn.Y ~= hn.Y or hn.Z ~= hn.Z or math.abs(hn.X) == math.huge or math.abs(hn.Y) == math.huge or math.abs(hn.Z) == math.huge then return nil end
	if dir:Dot(hn) > -0.05 then
		return nil
	end
	local flatDelta = Vector3.new(hp.X - root.Position.X, 0, hp.Z - root.Position.Z)
	local distance = flatDelta.Magnitude
	if distance ~= distance or math.abs(distance) == math.huge or distance > reach then
		return nil
	end
	local topY = hit.Position.Y
	local part = hit.Instance
	if part and part:IsA("BasePart") then
		local ok, boxCf, boxSize = pcall(function()
			local cf, size = part:GetBoundingBox()
			return cf, size
		end)
		if ok and boxCf and boxSize then
			topY = boxCf.Position.Y + boxSize.Y * 0.5
		end
	end
	if topY ~= topY or math.abs(topY) == math.huge then return nil end
	local floor = workspace:Raycast(root.Position, Vector3.new(0, -30, 0), params)
	-- The floor ray gives the feet height on the ground. In the air (no floor hit) use a rig-free fallback of
	-- 3 studs below the root; nothing here reads RigType, HipHeight or any rig part.
	local feetY = if floor then floor.Position.Y else root.Position.Y - 3.0
	if feetY ~= feetY or math.abs(feetY) == math.huge then feetY = root.Position.Y - 3.0 end
	local top = topY - feetY; if top ~= top or math.abs(top) == math.huge then return nil end
	return {
		distance = distance,
		top = top,
		topY = topY,
		feetY = feetY,
		normal = { x = hit.Normal.X, y = hit.Normal.Y, z = hit.Normal.Z },
		dir = { x = dir.X, z = dir.Z },
	}
end

local function safeNumber(value, fallback)
	local n = tonumber(value)
	if n == nil or n ~= n or math.abs(n) == math.huge then
		return fallback
	end
	return n
end

local function writeParkour(character, plan)
	if type(plan) ~= "table" then plan = {} end
	local stance = plan.stance
	if stance ~= "stand" and stance ~= "crouch" and stance ~= "prone" then stance = "stand" end
	local mode = plan.mode
	if type(mode) ~= "string" or not table.find(Parkour.MODES, mode) then mode = "ground" end
	if lastStance ~= stance then
		lastStance = stance
		player:SetAttribute("HG_Stance", stance)
		if character then
			character:SetAttribute("HG_Stance", stance)
		end
	end
	local height = safeNumber(plan.stanceHeight, 0)
	if lastStanceHeight ~= height then
		lastStanceHeight = height
		player:SetAttribute("HG_StanceHeight", height)
		if character then
			character:SetAttribute("HG_StanceHeight", height)
		end
	end
	local speed = safeNumber(plan.speed, 0)
	if lastStanceSpeed ~= speed then
		lastStanceSpeed = speed
		player:SetAttribute("HG_StanceSpeed", speed)
	end
	local staminaScale = safeNumber(plan.stamina, 0)
	if lastStanceStamina ~= staminaScale then
		lastStanceStamina = staminaScale
		player:SetAttribute("HG_StanceStamina", staminaScale)
	end
	local climbing = mode == "climb" or mode == "mantle"
	if lastClimb ~= climbing then
		lastClimb = climbing
		player:SetAttribute("HG_Climb", climbing)
		if character then
			character:SetAttribute("HG_Climb", climbing)
		end
	end
	local phase = plan.climbPhase
	if phase ~= "climb" and phase ~= "mantle" and phase ~= "none" then phase = "none" end
	if lastClimbPhase ~= phase then
		lastClimbPhase = phase
		player:SetAttribute("HG_ClimbPhase", phase)
	end
	local top = safeNumber(plan.climbTop, 0)
	if lastClimbTop ~= top then
		lastClimbTop = top
		player:SetAttribute("HG_ClimbTop", top)
	end
	local vaulting = mode == "vault"
	if lastVault ~= vaulting then
		lastVault = vaulting
		player:SetAttribute("HG_Vault", vaulting)
		if character then
			character:SetAttribute("HG_Vault", vaulting)
		end
	end
	local vaultHeight = if vaulting then safeNumber(plan.vaultHeight, 0) else 0
	if lastVaultHeight ~= vaultHeight then
		lastVaultHeight = vaultHeight
		player:SetAttribute("HG_VaultHeight", vaultHeight)
	end
	local vaultSpeed = if vaulting then safeNumber(plan.speed, 0) else 0
	if lastVaultSpeed ~= vaultSpeed then
		lastVaultSpeed = vaultSpeed
		player:SetAttribute("HG_VaultSpeed", vaultSpeed)
	end
	local sliding = mode == "slide"
	if lastSlide ~= sliding then
		lastSlide = sliding
		player:SetAttribute("HG_Slide", sliding)
		if character then
			character:SetAttribute("HG_Slide", sliding)
		end
	end
	local slideHeight = if sliding then safeNumber(plan.height, 0) else 0
	if lastSlideHeight ~= slideHeight then
		lastSlideHeight = slideHeight
		player:SetAttribute("HG_SlideHeight", slideHeight)
	end
	local rolling = mode == "roll"
	if lastRoll ~= rolling then
		lastRoll = rolling
		player:SetAttribute("HG_Roll", rolling)
		if character then
			character:SetAttribute("HG_Roll", rolling)
		end
	end
	local dashing = mode == "dash"
	if lastDash ~= dashing then
		lastDash = dashing
		player:SetAttribute("HG_Dash", dashing)
		if character then
			character:SetAttribute("HG_Dash", dashing)
		end
	end
	local wallrunning = mode == "wallrun"
	if lastWallRun ~= wallrunning then
		lastWallRun = wallrunning
		player:SetAttribute("HG_WallRun", wallrunning)
		if character then
			character:SetAttribute("HG_WallRun", wallrunning)
		end
	end
	local boosting = plan.boosting == true
	if lastBoost ~= boosting then
		lastBoost = boosting
		player:SetAttribute("HG_Boost", boosting)
		if character then
			character:SetAttribute("HG_Boost", boosting)
		end
	end
	if lastParkourMode ~= mode then
		lastParkourMode = mode
		player:SetAttribute("HG_ParkourMode", mode)
	end
end

local function stepSprint(dt)
	if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end
	local hum = humanoid()
	if not hum or not hum.Parent or (type(hum.Health) == "number" and not (hum.Health > 0)) or hum.Sit == true or hum.PlatformStand == true then
		active = false
		burstLeft = 0
		lastSprint = false
		lastBurst = 0
		player:SetAttribute("HG_Sprint", false)
		player:SetAttribute("HG_SprintBurst", 0)
		return
	end
	if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then
		active = false
		burstLeft = 0
		lastSprint = false
		lastBurst = 0
		player:SetAttribute("HG_Sprint", false)
		player:SetAttribute("HG_SprintBurst", 0)
		return
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if root then
		local vy = root.AssemblyLinearVelocity.Y
		if type(vy) == "number" and vy == vy and math.abs(vy) ~= math.huge and vy < 0 then
			parkourFallSpeed = math.max(parkourFallSpeed, -vy)
		end
	end
	local allowed = sprintAllowed(hum)
	local wantsSprint = requested and allowed

	-- ITEM 5: the one call to Parkour.step. Climb and stance are rules in Shared/Parkour; this caller reads
	-- the real input and wall, then applies the plan once. No camera, turn, wind or sprint number changes.
	local stanceRequest = player:GetAttribute("HG_StanceRequest")
	if type(stanceRequest) ~= "string" then
		stanceRequest = "stand"
	end
	stanceRequest = string.lower(stanceRequest)
	if stanceRequest ~= "stand" and stanceRequest ~= "crouch" and stanceRequest ~= "prone" then
		stanceRequest = "stand"
	end
	local forwardDown = forwardHeld(hum)
	local currentlyClimbing = parkour.mode == "climb" or parkour.mode == "mantle"
	local currentlyVaulting = parkour.mode == "vault"
	local jumpNow = parkourJump
	parkourJump = false
	local dashNow = parkourDash
	parkourDash = false
	local vaultObstacle = nil
	-- Pass 169: probe a vault only on jump intent while grounded and moving forward, not every frame.
	if root and jumpNow and isGrounded(hum) and not currentlyClimbing and not currentlyVaulting and forwardDown then
		local probe = probeVault(hum, root, character)
		if probe and Parkour.canVault(probe) then
			vaultObstacle = probe
			lastVaultObstacle = probe
		end
	end
	-- A valid jump+forward jump is a vault, not a jump: cancel any jump state before Parkour sees grounded.
	if jumpNow and vaultObstacle and not currentlyVaulting and parkour.mode == "ground" then
		hum.Jump = false
		local state = hum:GetState()
		if state == Enum.HumanoidStateType.Jumping or state == Enum.HumanoidStateType.Freefall then
			hum:ChangeState(Enum.HumanoidStateType.Running)
		end
	end
	local wallProbe = nil
	if root and not currentlyClimbing and not currentlyVaulting and forwardDown and not jumpNow then
		-- Pass 169: probe a wall at most 10 times a second, and only again when the facing direction changed.
		local now = os.clock()
		local moveDir = hum.MoveDirection
		local dirX, dirZ = moveDir.X, moveDir.Z
		if dirX ~= dirX or dirZ ~= dirZ or math.abs(dirX) == math.huge or math.abs(dirZ) == math.huge then dirX, dirZ = 0, 0 end
		local dirScale = math.max(math.abs(dirX), math.abs(dirZ))
		if dirScale > 0 then dirX, dirZ = dirX / dirScale, dirZ / dirScale end
		local flatMag = math.sqrt(dirX * dirX + dirZ * dirZ)
		if flatMag <= 0.1 then
			local look = root.CFrame.LookVector
			dirX, dirZ = look.X, look.Z
			if dirX ~= dirX or dirZ ~= dirZ or math.abs(dirX) == math.huge or math.abs(dirZ) == math.huge then dirX, dirZ = 0, 0 end
			local lookScale = math.max(math.abs(dirX), math.abs(dirZ))
			if lookScale > 0 then dirX, dirZ = dirX / lookScale, dirZ / lookScale end
			flatMag = math.sqrt(dirX * dirX + dirZ * dirZ)
		end
		if flatMag > 0.01 then
			dirX, dirZ = dirX / flatMag, dirZ / flatMag
		else
			dirX, dirZ = 0, 0
			wallProbeCache = nil
		end
		if wallProbeCache and (math.abs(wallProbeCache.dir.x - dirX) > 0.05 or math.abs(wallProbeCache.dir.z - dirZ) > 0.05) then
			wallProbeCache = nil
		end
		if not wallProbeCache and now - wallProbeAt >= 0.1 then
			wallProbeAt = now
			wallProbeCache = probeClimbWall(hum, root, character)
		end
		wallProbe = wallProbeCache
		-- A wall that passes either the climb rule or the wall-run guard reaches Parkour.
		if wallProbe and not Parkour.canClimb(wallProbe) and not Parkour.canWallRun(wallProbe) then
			wallProbe = nil
		end
	else
		wallProbeCache = nil
	end
	-- The stick takes over during a vault, so its captured direction is what Parkour sees until it ends.
	local moveInput = if currentlyVaulting and parkour.dir then
		{ x = parkour.dir.x, z = parkour.dir.z }
	else
		{ x = hum.MoveDirection.X, z = hum.MoveDirection.Z }
	-- R6 audit round 13: an exhausted bar forces walk 18, so Parkour must not see sprint 26.
	local sprintReady = wantsSprint and not stamina.exhausted and stamina.value > 0
	local plan = Parkour.step(parkour, {
		speed = if sprintReady then SPRINT_SPEED else WALK_SPEED,
		sprint = false,
		slide = slideHeld and sprintReady,
		dive = rollHeld,
		fallSpeed = parkourFallSpeed,
		dash = dashNow,
		boost = boostHeld,
		grounded = isGrounded(hum),
		forward = forwardDown,
		jump = jumpNow,
		move = moveInput,
		obstacle = vaultObstacle,
		wall = wallProbe,
		stance = stanceRequest,
	}, dt or 0)
	if isGrounded(hum) then parkourFallSpeed = 0 end
	local climbing = plan.mode == "climb" or plan.mode == "mantle"
	local vaulting = plan.mode == "vault"
	local sliding = plan.mode == "slide"
	local rolling = plan.mode == "roll"
	local dashing = plan.mode == "dash"
	local wallrunning = plan.mode == "wallrun"
	local boosting = plan.boosting == true
	local stanceActive = plan.stance == "crouch" or plan.stance == "prone"
	local action = climbing or stanceActive
	if action or vaulting then
		wantsSprint = false
	end
	if sliding then
		wantsSprint = false
	end
	if rolling then
		wantsSprint = false
	end
	if dashing then
		wantsSprint = false
	end
	if wallrunning then
		wantsSprint = false
	end
	if boosting then
		wantsSprint = false
	end
	local staminaSprint = SprintStamina.step(stamina, wantsSprint, dt)
	local want = wantsSprint and staminaSprint
	if action then
		SprintStamina.spend(stamina, dt or 0, plan.stamina or 0)
		want = false
	end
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
	if action or vaulting then
		speed = plan.speed
		active = false
		burstLeft = 0
	end
	if sliding then
		speed = plan.speed
		active = false
		burstLeft = 0
	end
	if rolling then
		speed = plan.speed
		active = false
		burstLeft = 0
	end
	if dashing then
		speed = plan.speed
		active = false
		burstLeft = 0
	end
	if wallrunning then
		speed = plan.speed
		active = false
		burstLeft = 0
	end
	if boosting then
		speed = plan.speed
		active = false
		burstLeft = 0
	end
	if climbing and root then
		if not parkourClimb then
			local climbDir = plan.dir
			parkourClimb = {
				dir = { x = safeNumber(climbDir and climbDir.x, 0), z = safeNumber(climbDir and climbDir.z, -1) },
				climbed = 0,
				top = safeNumber((if wallProbe then wallProbe.top else plan.climbTop), 0),
			}
		end
		local moveDt = dt or 0
		local liftRate = safeNumber(plan.lift, 0); if liftRate < 0 then liftRate = 0 end
		local dy = liftRate * moveDt
		local climbTop = safeNumber(parkourClimb.top, 0)
		local climbed = safeNumber(parkourClimb.climbed, 0)
		local remain = climbTop - climbed
		if remain < 0 then
			remain = 0
		end
		dy = math.min(dy, remain)
		parkourClimb.climbed = climbed + dy
		local dir = plan.dir or parkourClimb.dir or { x = 0, z = -1 }
		local dirX = safeNumber(dir and dir.x, 0); local dirZ = safeNumber(dir and dir.z, -1)
		local df = safeNumber(plan.climbForward, 0) * moveDt
		root.CFrame = root.CFrame + Vector3.new(dirX * df, dy, dirZ * df)
		root.AssemblyLinearVelocity = Vector3.zero
	elseif not climbing then
		parkourClimb = nil
	end
	if vaulting and root then
		if not parkourVault then
			local obs = vaultObstacle or lastVaultObstacle
			local dir = plan.dir or (obs and obs.dir) or { x = 0, z = -1 }
			parkourVault = {
				baseY = safeNumber(root.Position.Y, 0),
				height = tonumber(plan.vaultHeight) or (obs and tonumber(obs.height)) or Parkour.CFG.vault.rise,
				dir = { x = dir.x, z = dir.z },
				speed = tonumber(plan.speed) or Parkour.CFG.vault.speed,
				elapsed = 0,
				duration = math.max(Parkour.CFG.vault.time, 1e-3),
			}
		end
		local dtV = dt or 0
		local remain = math.max(0, parkourVault.duration - parkourVault.elapsed)
		local stepDt = math.min(dtV, remain)
		local vaultHeight = tonumber(parkourVault.height) or Parkour.CFG.vault.rise; if vaultHeight ~= vaultHeight or math.abs(vaultHeight) == math.huge or vaultHeight < 0 then vaultHeight = Parkour.CFG.vault.rise end
		local vaultSpeed = tonumber(parkourVault.speed) or Parkour.CFG.vault.speed; if vaultSpeed ~= vaultSpeed or math.abs(vaultSpeed) == math.huge or vaultSpeed < 0 then vaultSpeed = Parkour.CFG.vault.speed end
		local vaultDirX = tonumber(parkourVault.dir.x) or 0; if vaultDirX ~= vaultDirX or math.abs(vaultDirX) == math.huge then vaultDirX = 0 end
		local vaultDirZ = tonumber(parkourVault.dir.z) or -1; if vaultDirZ ~= vaultDirZ or math.abs(vaultDirZ) == math.huge then vaultDirZ = -1 end
		local vaultBaseY = tonumber(parkourVault.baseY) or root.Position.Y; if vaultBaseY ~= vaultBaseY or math.abs(vaultBaseY) == math.huge then vaultBaseY = root.Position.Y end
		if stepDt > 0 then
			parkourVault.elapsed = parkourVault.elapsed + stepDt
			local u = math.clamp(parkourVault.elapsed / parkourVault.duration, 0, 1)
			local rise = (vaultHeight + 0.2) * math.sin(math.pi * u)
			local target = Vector3.new(
				root.Position.X + vaultDirX * vaultSpeed * stepDt,
				vaultBaseY + rise,
				root.Position.Z + vaultDirZ * vaultSpeed * stepDt)
			root.CFrame = root.CFrame + (target - root.Position)
			root.AssemblyLinearVelocity = Vector3.zero
		end
	elseif parkourVault and plan.ended == "vault" and root then
		-- The arc has already travelled its full 0.45 s; land on the starting floor level and let go.
		local landingBaseY = safeNumber(parkourVault.baseY, safeNumber(root.Position.Y, 0))
		root.CFrame = root.CFrame + Vector3.new(0, landingBaseY - root.Position.Y, 0)
		parkourVault = nil
	elseif not vaulting then
		parkourVault = nil
	end
	if wallrunning and root then
		local v = root.AssemblyLinearVelocity
		if v.X ~= v.X or v.Y ~= v.Y or v.Z ~= v.Z or math.abs(v.X) == math.huge or math.abs(v.Y) == math.huge or math.abs(v.Z) == math.huge then v = Vector3.zero end
		root.AssemblyLinearVelocity = Vector3.new(v.X, 0, v.Z)
	end
	if not climbing and root and (plan.jump or (plan.lift or 0) > 0) then
		local lift = tonumber(plan.lift) or 0; if lift ~= lift or math.abs(lift) == math.huge or lift < 0 then lift = 0 end
		if lift > 0 then
			local v = root.AssemblyLinearVelocity
			local vx, vz = v.X, v.Z; if vx ~= vx or math.abs(vx) == math.huge then vx = 0 end; if vz ~= vz or math.abs(vz) == math.huge then vz = 0 end
			root.AssemblyLinearVelocity = Vector3.new(vx, lift, vz)
		end
	end
	writeParkour(character, plan)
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

-- ITEM 5: the stance control hook for Boofy's HUD. Setting the client attribute directly works too:
--   player:SetAttribute("HG_StanceRequest", "crouch")  -- or "prone", "stand"
-- A hold button writes "crouch"/"prone" on press and "stand" on release; a toggle writes once and the last
-- value stays. This function is the same write with a name check, for a button that prefers a call.
local STANCE_NAMES = { stand = true, crouch = true, prone = true }
local function requestStance(name)
	local s = if type(name) == "string" then string.lower(name) else "stand"
	if not STANCE_NAMES[s] then
		s = "stand"
	end
	player:SetAttribute("HG_StanceRequest", s)
	return s
end
_G.HG_stance = requestStance

-- C on desktop cycles stand -> crouch -> prone -> stand. One press is one cycle: InputBegan is the only edge,
-- `cKeyHeld` blocks a repeated press until InputEnded, and a focused text box leaves the stance untouched.
local STANCE_NEXT = { stand = "crouch", crouch = "prone", prone = "stand" }
local cKeyHeld = false
local function cycleStance()
	local current = string.lower(tostring(player:GetAttribute("HG_StanceRequest") or "stand"))
	local nextStance = STANCE_NEXT[current] or "crouch"
	return requestStance(nextStance)
end

-- the real key, held
UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.KeyCode == Enum.KeyCode.LeftShift or input.KeyCode == Enum.KeyCode.RightShift then
		press(true)
	elseif input.KeyCode == Enum.KeyCode.LeftControl or input.KeyCode == Enum.KeyCode.RightControl then
		slideHeld = true
	elseif input.KeyCode == Enum.KeyCode.LeftAlt or input.KeyCode == Enum.KeyCode.RightAlt then
		rollHeld = true
	elseif input.KeyCode == Enum.KeyCode.J then
		parkourDash = true
	elseif input.KeyCode == Enum.KeyCode.L then
		boostHeld = true
	elseif input.KeyCode == Enum.KeyCode.C then
		if cKeyHeld then
			return
		end
		cKeyHeld = true
		if UserInputService:GetFocusedTextBox() == nil then
			cycleStance()
		end
	end
end)
UserInputService.InputEnded:Connect(function(input)
	if input.KeyCode == Enum.KeyCode.LeftShift or input.KeyCode == Enum.KeyCode.RightShift then
		press(false)
	elseif input.KeyCode == Enum.KeyCode.LeftControl or input.KeyCode == Enum.KeyCode.RightControl then
		slideHeld = false
	elseif input.KeyCode == Enum.KeyCode.LeftAlt or input.KeyCode == Enum.KeyCode.RightAlt then
		rollHeld = false
	elseif input.KeyCode == Enum.KeyCode.L then
		boostHeld = false
	elseif input.KeyCode == Enum.KeyCode.C then
		cKeyHeld = false
	end
end)
local preserveStanceOnSettle = false
local function resetSpawn()
	local preserveStance = preserveStanceOnSettle
	preserveStanceOnSettle = false
	if not preserveStance then
		requestStance("stand")
	end
	cKeyHeld = false
	requested = false
	slideHeld = false
	rollHeld = false
	parkourDash = false
	boostHeld = false
	parkourFallSpeed = 0
	active = false
	burstLeft = 0
	lastSpeed = 0
	lastSprint = false
	lastBurst = -1
	SprintStamina.reset(stamina)
	lastStamina = -1
	lastStaminaSeconds = -1
	lastStaminaExhausted = nil
	lastStaminaSprinting = nil
	writeStamina()
	if not preserveStance then
		Parkour.clear(parkour)
		parkourClimb = nil
		parkourVault = nil
		parkourJump = false
		lastVaultObstacle = nil
		lastStance = nil
		lastStanceHeight = nil
		lastStanceSpeed = nil
		lastStanceStamina = nil
		lastClimb = nil
		lastClimbPhase = nil
		lastClimbTop = nil
		lastParkourMode = nil
		lastVault = nil
		lastVaultHeight = nil
		lastVaultSpeed = nil
	end
	local hum = humanoid()
	if hum and not preserveStance then
		writeParkour(player.Character, {
			mode = "ground", stance = "stand", stanceHeight = 0, speed = WALK_SPEED, stamina = 0,
		})
		writeAttributes(hum, WALK_SPEED)
	end
end
player.CharacterAdded:Connect(function(character)
	-- Clear the stance immediately on the new body. Waiting for the 0.6 s spawn settle left
	-- HG_Stance = "crouch" or "prone" from the old life, so StancePoseRunner could pose the
	-- fresh R6 rig crouched before resetSpawn ran.
	requestStance("stand")
	player:SetAttribute("HG_Stance", "stand")
	player:SetAttribute("HG_Climb", false)
	if character then
		character:SetAttribute("HG_Stance", "stand")
		character:SetAttribute("HG_Climb", false)
	end
	player:SetAttribute("HG_StanceHeight", 0)
	player:SetAttribute("HG_StanceSpeed", 0)
	player:SetAttribute("HG_StanceStamina", 0)
	player:SetAttribute("HG_ClimbPhase", "none")
	player:SetAttribute("HG_ClimbTop", 0)
	player:SetAttribute("HG_ParkourMode", "ground")
	if character then
		character:SetAttribute("HG_StanceHeight", 0)
		character:SetAttribute("HG_ClimbPhase", "none")
		character:SetAttribute("HG_ClimbTop", 0)
	end
	Parkour.clear(parkour)
	parkourClimb = nil
	parkourVault = nil
	parkourJump = false
	lastVaultObstacle = nil
	lastStance = nil
	lastStanceHeight = nil
	lastStanceSpeed = nil
	lastStanceStamina = nil
	lastClimb = nil
	lastClimbPhase = nil
	lastClimbTop = nil
	lastParkourMode = nil
	lastVault = nil
	lastVaultHeight = nil
	lastVaultSpeed = nil
	probeParams = nil
	probeParamsChar = nil
	wallProbeCache = nil
	wallProbeAt = 0
	player:SetAttribute("HG_Vault", false)
	player:SetAttribute("HG_VaultHeight", 0)
	player:SetAttribute("HG_VaultSpeed", 0)
	player:SetAttribute("HG_Slide", false)
	player:SetAttribute("HG_SlideHeight", 0)
	player:SetAttribute("HG_Roll", false)
	player:SetAttribute("HG_Dash", false)
	player:SetAttribute("HG_WallRun", false)
	player:SetAttribute("HG_Boost", false)
	if character then
		character:SetAttribute("HG_Vault", false)
		character:SetAttribute("HG_VaultHeight", 0)
		character:SetAttribute("HG_VaultSpeed", 0)
		character:SetAttribute("HG_Slide", false)
		character:SetAttribute("HG_SlideHeight", 0)
		character:SetAttribute("HG_Roll", false)
		character:SetAttribute("HG_Dash", false)
		character:SetAttribute("HG_WallRun", false)
		character:SetAttribute("HG_Boost", false)
	end
	lastSlide = nil
	lastSlideHeight = nil
	lastRoll = nil
	lastDash = nil
	lastWallRun = nil
	lastBoost = nil
	preserveStanceOnSettle = true
	task.wait(0.6)
	if player.Character ~= character then
		return
	end
	resetSpawn()
end)
player.CharacterRemoving:Connect(function()
	Parkour.clear(parkour)
	parkourClimb = nil
	parkourVault = nil
	parkourJump = false
	probeParams = nil
	probeParamsChar = nil
	wallProbeCache = nil
	wallProbeAt = 0
	requested = false
	slideHeld = false
	rollHeld = false
	parkourDash = false
	boostHeld = false
	parkourFallSpeed = 0
	active = false
	burstLeft = 0
	lastSprint = false
	lastBurst = 0
	if jumpConn then jumpConn:Disconnect(); jumpConn = nil end; jumpCharacter = nil
	player:SetAttribute("HG_Sprint", false)
	player:SetAttribute("HG_SprintBurst", 0)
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
	if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end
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
