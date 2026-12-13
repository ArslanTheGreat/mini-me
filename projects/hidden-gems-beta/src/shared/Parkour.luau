--!nonstrict
-- ReplicatedStorage/Shared/Parkour
-- Pass 163: the parkour set, step 6 of the owner's order, each move behind its own switch.
--
-- WHAT THIS IS AND IS NOT
--   The rules, not the art. Every frame the module answers one question: what is the character allowed to do now,
--   and what does the move do to the speed and the direction. The poses come later from the same IK path the
--   swing uses (`PickaxeIK`), so nothing here touches a limb, a joint, a camera or a part.
--
-- WHO CALLS IT
--   `Parkour.step(state, input, dt)` once per frame, with `state = Parkour.new()` made once per character. The
--   returned plan is plain numbers: mode, speed, direction, the lift to add, the height to crouch, whether a jump
--   may start, and whether a move ended this frame. The caller applies it to the humanoid; this module never does.
--
-- THE ONE RULE THAT MATTERS MOST
--   With every flag off the module does nothing at all: `step` returns `mode = "off"` and the base speed, with no
--   timer, cooldown, energy or height touched. The owner will ship with some of these off, so that case is tested
--   first.
--
-- SPEED BOUNDS
--   Walk 18 and sprint 26 stay the base. A move may raise the speed, never below the base: every plan's speed is
--   clamped to 18 .. 60, and 60 is the dash.

local Parkour = {}

Parkour.CFG = {
	walk = 18,
	sprint = 26,

	slide = { on = true, minSpeed = 24, speed = 30, decay = 12, time = 0.85, floor = 20, height = 2.0,
		cooldown = 0.35 },
	slideJump = { on = true, up = 34 },

	roll = { on = true, speed = 26, time = 0.55, cooldown = 0.9, minFall = 40, minSpeed = 20 },

	vault = { on = true, rise = 4.0, forward = 6.0, reach = 5.0, clear = 4.5, speed = 24, time = 0.45,
		cooldown = 0.6, minSpeed = 16 },

	dash = { on = true, speed = 60, time = 0.18, cooldown = 1.2, uses = 2 },

	boost = { on = true, top = 36, drain = 0.4, refill = 0.2, minStart = 0.25 },

	wallRun = { on = true, minSpeed = 22, time = 1.1, stick = 0.9, push = 8, cooldown = 0.5 },
}

Parkour.MAX_SPEED = 60
Parkour.MODES = { "ground", "air", "slide", "roll", "vault", "dash", "wallrun", "off" }

local COOLDOWNS = { "dash", "roll", "vault", "wallrun", "slide" }

-- A fresh state, one per character. Everything a move can leave behind lives here, so `clear` can wipe it.
function Parkour.new()
	return {
		mode = "ground",
		t = 0,
		speed = Parkour.CFG.walk,
		dir = { x = 0, z = -1 },
		height = 0,
		cooldown = { dash = 0, roll = 0, vault = 0, wallrun = 0, slide = 0 },
		uses = Parkour.CFG.dash.uses,
		energy = 1,
		boosting = false,
		wasGrounded = true,
		ended = nil,
	}
end

-- Every flag off, on one line, so the caller and a test can ask without reading seven tables.
function Parkour.anyOn(): boolean
	for _, name in ipairs({ "slide", "slideJump", "roll", "vault", "dash", "boost", "wallRun" }) do
		if Parkour.CFG[name].on then
			return true
		end
	end
	return false
end

-- Wipe every move and timer, so a respawn, a death or a leave cannot leave the character mid-move.
function Parkour.clear(state)
	if not state then
		return false
	end
	for _, key in ipairs(COOLDOWNS) do
		state.cooldown[key] = 0
	end
	state.mode = "ground"
	state.t = 0
	state.height = 0
	state.speed = Parkour.CFG.walk
	state.boosting = false
	state.ended = nil
	return true
end

local function unit(move)
	local x = (move and move.x) or 0
	local z = (move and move.z) or 0
	local m = math.sqrt(x * x + z * z)
	if m < 0.01 then
		return nil
	end
	return { x = x / m, z = z / m }
end

local function clampSpeed(v)
	return math.clamp(v, Parkour.CFG.walk, Parkour.MAX_SPEED)
end

-- Is the obstacle in front low enough to vault and clear enough above? `obstacle` is either nil or
-- { height = <top above the feet>, distance = <from the character>, clear = <free space above the top> }.
local function canVault(obstacle)
	local V = Parkour.CFG.vault
	if not (V.on and obstacle) then
		return false
	end
	if obstacle.distance == nil or obstacle.distance > V.reach then
		return false
	end
	if obstacle.height == nil or obstacle.height > V.rise then
		return false
	end
	return (obstacle.clear or 0) >= V.clear
end

-- One frame. `input` is a plain table:
--   sprint, jump, dive (a direction press), boost (held), dash (pressed this frame),
--   grounded, speed, fallSpeed, move = {x, z}, obstacle, wall = {distance, normal = {x, z}} or nil
-- Returns the plan: mode, speed, dir, lift, height, jump, allowedJump, ended.
function Parkour.step(state, input, dt)
	local CFG = Parkour.CFG
	input = input or {}
	dt = math.max(dt or 0, 0)

	local base = if input.sprint then CFG.sprint else CFG.walk
	local dir = unit(input.move) or state.dir
	state.dir = dir
	local inSpeed = math.max(input.speed or base, CFG.walk)

	-- Every flag off: nothing is touched. No timer, no cooldown, no energy, no height. This is the shipped-off case.
	if not Parkour.anyOn() then
		return {
			mode = "off", speed = math.clamp(inSpeed, CFG.walk, Parkour.MAX_SPEED), dir = dir,
			lift = 0, height = 0, jump = false, allowedJump = input.grounded == true, ended = nil,
		}
	end

	for _, key in ipairs(COOLDOWNS) do
		state.cooldown[key] = math.max(0, (state.cooldown[key] or 0) - dt)
	end
	state.t = math.max(0, (state.t or 0) - dt)
	state.ended = nil

	local grounded = input.grounded == true
	local landed = grounded and not state.wasGrounded
	state.wasGrounded = grounded
	if landed then
		state.uses = CFG.dash.uses
	end
	if state.mode == "ground" and not grounded then
		state.mode = "air"
	elseif state.mode == "air" and grounded then
		state.mode = "ground"
	end

	-- boost: held, drains, ends when empty and cannot restart until it refills past the start line
	if input.boost and CFG.boost.on and state.energy >= CFG.boost.minStart then
		state.boosting = true
	elseif not input.boost then
		state.boosting = false
	end
	if state.boosting then
		state.energy = math.max(0, state.energy - CFG.boost.drain * dt)
		if state.energy <= 0 then
			state.boosting = false
		end
	else
		state.energy = math.min(1, state.energy + CFG.boost.refill * dt)
	end

	state.speed = inSpeed
	local jumpOut = false
	local lift = 0

	-- a move in progress
	if state.mode == "slide" then
		local S = CFG.slide
		state.speed = math.max(state.speed - S.decay * dt, S.floor)
		if not S.on or not grounded then
			state.mode = "ground"
			state.height = 0
			state.cooldown.slide = S.cooldown
			state.ended = "slide"
		elseif input.jump and CFG.slideJump.on then
			jumpOut = true
			lift = CFG.slideJump.up
			state.mode = "air"
			state.t = 0
			state.height = 0
			state.ended = "slide"
		elseif input.dive and CFG.roll.on and state.cooldown.roll <= 0 then
			-- a direction press out of a slide is a roll, and the slide's speed carries into it
			state.cooldown.slide = S.cooldown
			state.mode = "roll"
			state.t = CFG.roll.time
			state.cooldown.roll = CFG.roll.cooldown
			state.height = 0
			state.speed = math.max(state.speed, CFG.roll.speed)
		elseif state.t <= 0 or state.speed <= S.floor then
			state.mode = "ground"
			state.height = 0
			state.cooldown.slide = S.cooldown
			state.ended = "slide"
		end
	elseif state.mode == "roll" then
		local R = CFG.roll
		state.speed = math.max(state.speed, R.speed)
		if not R.on or state.t <= 0 then
			state.mode = if grounded then "ground" else "air"
			state.height = 0
			state.ended = "roll"
		end
	elseif state.mode == "vault" then
		local V = CFG.vault
		state.speed = math.max(state.speed, V.speed)
		if not V.on or state.t <= 0 then
			state.mode = if grounded then "ground" else "air"
			state.height = 0
			state.ended = "vault"
		end
	elseif state.mode == "dash" then
		local D = CFG.dash
		state.speed = math.max(state.speed, D.speed)
		if not D.on or state.t <= 0 then
			state.mode = if grounded then "ground" else "air"
			state.ended = "dash"
		end
	elseif state.mode == "wallrun" then
		local W = CFG.wallRun
		local wall = input.wall
		if not W.on or state.t <= 0 or grounded or wall == nil then
			state.mode = if grounded then "ground" else "air"
			state.cooldown.wallrun = W.cooldown
			state.ended = "wallrun"
		elseif input.jump then
			jumpOut = true
			lift = CFG.slideJump.up * 0.8
			state.mode = "air"
			state.cooldown.wallrun = W.cooldown
			state.ended = "wallrun"
		else
			-- held against the wall: the run keeps the speed and the caller holds the height, so the fall is off
			state.speed = math.max(state.speed, W.minSpeed)
		end
	end

	-- starting a move, in priority order: vault, dash, slide, roll
	if state.ended == nil then
		if state.mode == "ground" and canVault(input.obstacle) and state.cooldown.vault <= 0 then
			state.mode = "vault"
			state.t = CFG.vault.time
			state.cooldown.vault = CFG.vault.cooldown
			state.height = CFG.vault.rise
		elseif CFG.dash.on and (state.mode == "ground" or state.mode == "air") and input.dash
			and state.uses > 0 and state.cooldown.dash <= 0 then
			state.mode = "dash"
			state.t = CFG.dash.time
			state.uses = state.uses - 1
			state.cooldown.dash = CFG.dash.cooldown
			state.speed = math.max(state.speed, CFG.dash.speed)
		elseif CFG.slide.on and state.mode == "ground" and grounded and input.sprint
			and state.speed >= CFG.slide.minSpeed and state.cooldown.slide <= 0 then
			state.mode = "slide"
			state.t = CFG.slide.time
			state.speed = math.max(state.speed, CFG.slide.speed)
			state.height = CFG.slide.height
		elseif CFG.roll.on and state.mode == "ground" and grounded and input.dive and state.cooldown.roll <= 0
			and state.speed >= CFG.roll.minSpeed then
			state.mode = "roll"
			state.t = CFG.roll.time
			state.cooldown.roll = CFG.roll.cooldown
			state.height = 0
		elseif CFG.roll.on and state.mode == "ground" and grounded and landed
			and (input.fallSpeed or 0) >= CFG.roll.minFall and state.cooldown.roll <= 0 then
			state.mode = "roll"
			state.t = CFG.roll.time
			state.cooldown.roll = CFG.roll.cooldown
		elseif CFG.wallRun.on and state.mode == "air" and not grounded and input.wall
			and state.speed >= CFG.wallRun.minSpeed and state.cooldown.wallrun <= 0 then
			state.mode = "wallrun"
			state.t = CFG.wallRun.time
			state.height = 0
		end
	end

	if state.boosting then
		state.speed = math.max(state.speed, CFG.boost.top)
	end
	state.speed = clampSpeed(state.speed)

	local jumpAllowed = grounded or (state.mode == "slide" and CFG.slideJump.on)
	return {
		mode = state.mode,
		speed = state.speed,
		dir = state.dir,
		lift = lift,
		height = state.height,
		jump = jumpOut,
		allowedJump = jumpAllowed,
		ended = state.ended,
	}
end

return Parkour
