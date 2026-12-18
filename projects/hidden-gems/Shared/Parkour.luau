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
--
-- PASS 334: ITEM 5 STAGE 1-2 - CLIMB, CROUCH AND PRONE.
--   Climb: a wall within 10 degrees of vertical, within forward reach 3.0 studs, top up to 8.0 studs above the
--   feet. Holding forward into it starts a 0.60 s climb at 10 studs/s, then a 0.25 s mantle. Releasing forward
--   or pressing jump ends it. It needs no second touch: the two phases run automatically. Stamina 1.25x sprint.
--   Crouch: 3.2 studs tall, speed 10 studs/s, stamina 0.5x sprint. Prone: 1.0 stud tall, speed 6 studs/s,
--   stamina 0.75x sprint. Stance is requested by `input.stance` ("stand", "crouch", "prone"); this module
--   still writes nothing - the one caller applies WalkSpeed, movement and the request attribute.
-- PASS 335: ITEM 8 - VAULT WIRED. A player holds forward and presses jump once near an obstacle 2.0 to 4.0
--   studs high with a flat top, clearance above and a floor behind. The vault runs 0.45 s, takes the stick
--   (captures the direction at the start), and keeps the forward speed (24 minimum, 26 sprint stays 26).
--   No jump or a rejected obstacle leaves the normal jump alone in the caller.

local Parkour = {}

Parkour.CFG = {
	walk = 18,
	sprint = 26,

	slide = { on = true, minSpeed = 24, speed = 30, decay = 12, time = 0.85, floor = 20, height = 2.0,
		cooldown = 0.35 },
	slideJump = { on = true, up = 34 },

	roll = { on = true, speed = 26, time = 0.55, cooldown = 0.9, minFall = 40, minSpeed = 20 },

	vault = { on = true, minHeight = 2.0, rise = 4.0, forward = 6.0, reach = 5.0, clear = 4.5, speed = 24,
		time = 0.45, cooldown = 0.6, minSpeed = 16 },

	dash = { on = true, speed = 60, time = 0.18, cooldown = 1.2, uses = 2 },

	boost = { on = true, top = 36, drain = 0.4, refill = 0.2, minStart = 0.25 },

	wallRun = { on = true, minSpeed = 22, time = 1.1, stick = 0.9, push = 8, cooldown = 0.5 },

	-- ITEM 5. The three new states are stages 1 and 2 of plans/CLIMB-CROUCH.md.
	climb = { on = true, speed = 10, maxTilt = 10, reach = 3.0, maxTop = 8.0, climbTime = 0.60,
		mantleTime = 0.25, stamina = 1.25 },
	crouch = { on = true, height = 3.2, speed = 10, stamina = 0.5 },
	prone = { on = true, height = 1.0, speed = 6, stamina = 0.75 },
}

Parkour.MAX_SPEED = 60
Parkour.MODES = { "ground", "air", "slide", "roll", "vault", "dash", "wallrun", "climb", "mantle",
	"crouch", "prone", "off" }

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
		phase = nil,
		stance = "stand",
		climbTop = nil,
		climbDistance = nil,
		climbNormal = nil,
		vaultHeight = nil,
		vaultDir = nil,
	}
end

-- Every flag off, on one line, so the caller and a test can ask without reading the tables. The three Item 5
-- flags count here too: with them all off the module still does nothing at all.
function Parkour.anyOn(): boolean
	for _, name in ipairs({ "slide", "slideJump", "roll", "vault", "dash", "boost", "wallRun",
		"climb", "crouch", "prone" }) do
		if Parkour.CFG[name].on then
			return true
		end
	end
	return false
end

-- Wipe every move and timer, so a respawn, a death or a leave cannot leave the character mid-move.
function Parkour.clear(state)
	if type(state) ~= "table" then
		return false
	end
	if type(state.cooldown) ~= "table" then
		state.cooldown = {}
	end
	for _, key in ipairs(COOLDOWNS) do
		state.cooldown[key] = 0
	end
	state.mode = "ground"
	state.t = 0
	state.height = 0
	state.speed = Parkour.CFG.walk
	state.energy = 1
	state.uses = Parkour.CFG.dash.uses
	state.wasGrounded = true
	state.dir = { x = 0, z = -1 }
	state.boosting = false
	state.ended = nil
	state.phase = nil
	state.stance = "stand"
	state.climbTop = nil
	state.climbDistance = nil
	state.climbNormal = nil
	state.vaultHeight = nil
	state.vaultDir = nil
	return true
end

local function unit(move)
	if type(move) ~= "table" then move = nil end
	local rx, rz = move and move.x, move and move.z
	local x = if type(rx) == "number" or type(rx) == "string" then tonumber(rx) or 0 else 0; if x ~= x or math.abs(x) == math.huge then x = 0 end
	local z = if type(rz) == "number" or type(rz) == "string" then tonumber(rz) or 0 else 0; if z ~= z or math.abs(z) == math.huge then z = 0 end
	local scale = math.max(math.abs(x), math.abs(z))
	if scale <= 0 then
		return nil
	end
	local ux, uz = x / scale, z / scale
	local m = math.sqrt(ux * ux + uz * uz)
	if m < 0.01 then
		return nil
	end
	return { x = ux / m, z = uz / m }
end

local function clampSpeed(v)
	return math.clamp(v, Parkour.CFG.walk, Parkour.MAX_SPEED)
end

-- The wall normal in a plain table. A wall standing vertical has normal.y = 0. Missing x/z components are 0.
local function wallNormal(wall)
	if type(wall) ~= "table" then return 0, 0, 0 end; local n = wall.normal
	if type(n) ~= "table" then
		return 0, 0, 0
	end
	if type(n.x) ~= "number" and type(n.x) ~= "string" then n.x = 0 end; if type(n.y) ~= "number" and type(n.y) ~= "string" then n.y = 0 end; if type(n.z) ~= "number" and type(n.z) ~= "string" then n.z = 0 end; return tonumber(n.x) or 0, tonumber(n.y) or 0, tonumber(n.z) or 0
end

-- How far the wall leans off vertical, in degrees. A vertical wall is 0; a floor is 90.
function Parkour.wallTilt(wall): number
	local nx, ny, nz = wallNormal(wall)
	if nx ~= nx or ny ~= ny or nz ~= nz or math.abs(nx) == math.huge or math.abs(ny) == math.huge or math.abs(nz) == math.huge then
		return 90
	end
	local len = math.sqrt(nx * nx + ny * ny + nz * nz)
	if len < 1e-6 then
		return 0
	end
	local up = math.clamp(math.abs(ny) / len, 0, 1)
	return math.deg(math.asin(up))
end

-- Can this wall start a climb? Within the forward reach, within 10 degrees of vertical, and its top is above
-- the feet and no more than 8.0 studs up. This is exported so the caller and a test ask the same question.
function Parkour.canClimb(wall): boolean
	local C = Parkour.CFG.climb
	if not C.on or type(wall) ~= "table" then
		return false
	end
	local n = wall.normal
	if type(n) ~= "table" then return false end
	if type(n.x) ~= "number" and type(n.x) ~= "string" then n.x = 0 end; if type(n.y) ~= "number" and type(n.y) ~= "string" then n.y = 0 end; if type(n.z) ~= "number" and type(n.z) ~= "string" then n.z = 0 end; local nx, ny, nz = tonumber(n.x) or 0, tonumber(n.y) or 0, tonumber(n.z) or 0
	if nx ~= nx or ny ~= ny or nz ~= nz or math.abs(nx) == math.huge or math.abs(ny) == math.huge or math.abs(nz) == math.huge then return false end
	if nx * nx + ny * ny + nz * nz < 1e-12 then return false end
	if type(wall.distance) ~= "number" and type(wall.distance) ~= "string" then wall.distance = nil end; local distance = tonumber(wall.distance)
	if distance == nil or distance ~= distance or math.abs(distance) == math.huge or distance < 0 or distance > C.reach + 1e-6 then
		return false
	end
	if Parkour.wallTilt(wall) > C.maxTilt + 1e-6 then
		return false
	end
	if type(wall.top) ~= "number" and type(wall.top) ~= "string" then wall.top = nil end; local top = tonumber(wall.top)
	if top == nil or top ~= top or math.abs(top) == math.huge or top <= 0 or top > C.maxTop + 1e-6 then
		return false
	end
	return true
end

-- Can this obstacle start a vault? It must be 2.0 to 4.0 studs high, within reach, with 4.5 studs of clear
-- air above the top and a floor behind. `flat` and `floorBehind` come from the caller's probe; nil keeps the
-- older plain-obstacle API working, while an explicit false rejects it. This is exported so the caller and a
-- test ask the same question.
function Parkour.canVault(obstacle): boolean
	local V = Parkour.CFG.vault
	if not (V.on and type(obstacle) == "table") then
		return false
	end
	if type(obstacle.distance) ~= "number" and type(obstacle.distance) ~= "string" then obstacle.distance = nil end; if type(obstacle.height) ~= "number" and type(obstacle.height) ~= "string" then obstacle.height = nil end; if type(obstacle.clear) ~= "number" and type(obstacle.clear) ~= "string" then obstacle.clear = 0 end; local distance = tonumber(obstacle.distance)
	if distance == nil or distance ~= distance or math.abs(distance) == math.huge or distance < 0 or distance > V.reach + 1e-6 then
		return false
	end
	local height = tonumber(obstacle.height)
	if height == nil or height ~= height or math.abs(height) == math.huge or height < V.minHeight - 1e-6 or height > V.rise + 1e-6 then
		return false
	end
	local clear = tonumber(obstacle.clear) or 0; if clear ~= clear or math.abs(clear) == math.huge then clear = 0 end
	if clear < V.clear - 1e-6 then
		return false
	end
	if obstacle.flat ~= nil and obstacle.flat ~= true then return false end
	if obstacle.floorBehind ~= nil and obstacle.floorBehind ~= true then return false end
	return true
end

-- One frame. `input` is a plain table:
--   sprint, jump, dive (a direction press), boost (held), dash (pressed this frame),
--   grounded, speed, fallSpeed, move = {x, z}, obstacle, wall = {distance, normal = {x, y, z}, top},
--   forward (held into a wall), stance = "stand" | "crouch" | "prone"
-- Returns the plan: mode, speed, dir, lift, height, jump, allowedJump, ended, stance, stamina,
-- staminaScale, stanceHeight, climbPhase, climbLeft, climbTop, climbForward.
function Parkour.step(state, input, dt)
	local CFG = Parkour.CFG
	if type(input) ~= "table" then input = {} end; input = input or {}
	if type(state) ~= "table" then return { mode = "off", speed = CFG.walk, dir = { x = 0, z = -1 }, lift = 0, height = 0, jump = false, allowedJump = input.grounded == true, ended = nil, stance = "stand", stamina = 0, staminaScale = 0, stanceHeight = 0 } end
	if type(dt) ~= "number" and type(dt) ~= "string" then dt = 0 end; dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end
	if type(state.mode) ~= "string" or not table.find(Parkour.MODES, state.mode) or state.mode == "off" then state.mode = "ground" end
	state.height = tonumber(state.height) or 0; if state.height ~= state.height or math.abs(state.height) == math.huge or state.height < 0 then state.height = 0 end
	if type(input.sprint) ~= "boolean" then input.sprint = nil end
	if type(input.jump) ~= "boolean" then input.jump = false end
	if type(input.dash) ~= "boolean" then input.dash = false end
	if type(input.boost) ~= "boolean" then input.boost = false end
	if type(input.dive) ~= "boolean" then input.dive = false end

	local base = if input.sprint then CFG.sprint else CFG.walk
	local dir = unit(input.move) or state.dir
	if type(dir) ~= "table" then dir = { x = 0, z = -1 } end; local rx, rz = dir.x, dir.z; local ddx = if type(rx) == "number" or type(rx) == "string" then tonumber(rx) or 0 else 0; local ddz = if type(rz) == "number" or type(rz) == "string" then tonumber(rz) or 0 else 0; if ddx ~= ddx or ddz ~= ddz or math.abs(ddx) == math.huge or math.abs(ddz) == math.huge then ddx, ddz = 0, -1 end; if ddx == 0 and ddz == 0 then ddx, ddz = 0, -1 end; dir = { x = ddx, z = ddz }
	state.dir = dir
	local rawInput = input.speed; local rawSpeed = if type(rawInput) == "number" or type(rawInput) == "string" then tonumber(rawInput) or base else base; if rawSpeed ~= rawSpeed or math.abs(rawSpeed) == math.huge then rawSpeed = base end
	local inSpeed = math.max(rawSpeed, CFG.walk)
	if type(input.fallSpeed) ~= "number" and type(input.fallSpeed) ~= "string" then input.fallSpeed = 0 end; local fallSpeed = tonumber(input.fallSpeed) or 0; if fallSpeed ~= fallSpeed or math.abs(fallSpeed) == math.huge then fallSpeed = 0 end

	-- Every flag off: nothing is touched. No timer, no cooldown, no energy, no height. This is the shipped-off case.
	if not Parkour.anyOn() then
		return {
			mode = "off", speed = math.clamp(inSpeed, CFG.walk, Parkour.MAX_SPEED), dir = dir,
			lift = 0, height = 0, jump = false, allowedJump = input.grounded == true, ended = nil,
			stance = "stand", stamina = 0, staminaScale = 0, stanceHeight = 0,
		}
	end

	if type(state.cooldown) ~= "table" then state.cooldown = {} end
	for _, key in ipairs(COOLDOWNS) do
		if type(state.cooldown[key]) ~= "number" and type(state.cooldown[key]) ~= "string" then state.cooldown[key] = 0 end; local cd = tonumber(state.cooldown[key]) or 0; if cd ~= cd or math.abs(cd) == math.huge or cd < 0 then cd = 0 end; state.cooldown[key] = math.max(0, cd - dt)
	end
	if type(state.t) ~= "number" and type(state.t) ~= "string" then state.t = 0 end; local stateT = tonumber(state.t) or 0; if stateT ~= stateT or math.abs(stateT) == math.huge or stateT < 0 then stateT = 0 end; state.t = stateT
	state.t = math.max(0, (state.t or 0) - dt)
	state.ended = nil
	if type(state.uses) ~= "number" and type(state.uses) ~= "string" then state.uses = CFG.dash.uses end; local uses = tonumber(state.uses) or CFG.dash.uses; if uses ~= uses or math.abs(uses) == math.huge or uses < 0 then uses = CFG.dash.uses end; state.uses = math.floor(uses)
	if type(state.energy) ~= "number" and type(state.energy) ~= "string" then state.energy = 1 end; local energy = tonumber(state.energy) or 1; if energy ~= energy or math.abs(energy) == math.huge or energy < 0 then energy = 1 end; state.energy = math.clamp(energy, 0, 1)
	if type(state.boosting) ~= "boolean" then state.boosting = false end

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
	if state.mode ~= "ground" and state.mode ~= "air" then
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

	-- a move in progress. Climb is two phases: 0.60 s up the wall, then 0.25 s mantle onto the top.
	-- Releasing forward or pressing jump ends either phase at once. Nothing else is needed to finish: the two
	-- phases run on their own, so one held forward press never needs a second touch.
	if state.mode == "climb" or state.mode == "mantle" then
		local C = CFG.climb
		if not C.on or input.jump or input.forward ~= true then
			state.mode = if grounded then "ground" else "air"
			state.height = 0
			state.t = 0
			state.phase = nil
			state.stance = "stand"
			state.ended = "climb"
			state.climbTop = nil
			state.climbDistance = nil
			state.climbNormal = nil
		elseif state.mode == "climb" and state.t <= 1e-6 then
			state.mode = "mantle"
			state.phase = "mantle"
			state.t = C.mantleTime
		elseif state.mode == "mantle" and state.t <= 1e-6 then
			state.mode = if grounded then "ground" else "air"
			state.height = 0
			state.t = 0
			state.phase = nil
			state.stance = "stand"
			state.ended = "climb"
			state.climbTop = nil
			state.climbDistance = nil
			state.climbNormal = nil
		end
	elseif state.mode == "slide" then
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
		if type(state.vaultDir) ~= "table" then state.vaultDir = nil end
		if state.vaultHeight ~= nil then local vaultHeightNow = tonumber(state.vaultHeight) or 0; if vaultHeightNow ~= vaultHeightNow or math.abs(vaultHeightNow) == math.huge or vaultHeightNow < 0 then vaultHeightNow = 0 end; state.vaultHeight = vaultHeightNow end
		if state.vaultDir then
			-- The stick took over at the start: steering during the vault cannot turn the arc.
			state.dir = state.vaultDir
		end
		if not V.on or state.t <= 1e-6 then
			state.mode = if grounded then "ground" else "air"
			state.height = 0
			state.vaultHeight = nil
			state.vaultDir = nil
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
		if not W.on or state.t <= 0 or grounded or type(wall) ~= "table" then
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

	-- Vault starts on one jump press while forward is held at a valid obstacle. It runs before climb so a jump
-- pressed at a low flat-top obstacle vaults instead of starting a climb; with no jump held forward still
-- climbs as before. The start captures the stick direction and the obstacle height for the caller's arc.
	if state.ended == nil and state.mode == "ground" and grounded and input.jump == true and input.forward == true
		and CFG.vault.on and state.speed >= CFG.vault.minSpeed and Parkour.canVault(input.obstacle)
		and state.cooldown.vault <= 0 then
		local V = CFG.vault
		state.mode = "vault"
		state.t = V.time
		state.cooldown.vault = V.cooldown
		state.height = V.rise
		state.speed = math.max(state.speed, V.speed)
		if type(input.obstacle.height) ~= "number" and type(input.obstacle.height) ~= "string" then input.obstacle.height = nil end; state.vaultHeight = math.clamp(tonumber(input.obstacle.height) or V.rise, V.minHeight, V.rise)
		state.vaultDir = { x = state.dir.x, z = state.dir.z }
		state.boosting = false
	end

	-- Climb starts when forward is held into a valid wall. It comes before the other ground moves so holding
	-- forward at a wall always climbs; no extra key is needed to enter the mantle.
	if state.ended == nil and CFG.climb.on and input.forward == true and Parkour.canClimb(input.wall)
		and (state.mode == "ground" or state.mode == "air" or state.mode == "crouch" or state.mode == "prone") then
		local C = CFG.climb
		local wall = input.wall
		local nx, ny, nz = wallNormal(wall)
		local flat = math.sqrt(nx * nx + nz * nz)
		if flat > 1e-6 then
			state.dir = { x = -nx / flat, z = -nz / flat }
		end
		state.mode = "climb"
		state.phase = "climb"
		state.t = C.climbTime
		state.height = 0
		state.stance = "stand"
		state.boosting = false
		if type(wall.top) ~= "number" and type(wall.top) ~= "string" then wall.top = nil end; state.climbTop = tonumber(wall.top) or 0
		if type(wall.distance) ~= "number" and type(wall.distance) ~= "string" then wall.distance = nil end; state.climbDistance = tonumber(wall.distance) or 0
		state.climbNormal = { x = nx, y = ny, z = nz }
	end

	local climbing = state.mode == "climb" or state.mode == "mantle"

	-- STANCE. The control writes `stance` in the input; nil keeps the current stance so a held or toggled
	-- request works. Crouch and prone are only allowed while no old move or climb owns the body, and they run
	-- before the old ground starts so a stance request is never turned into a slide by a held sprint.
	local requested = nil
	if type(input.stance) == "string" then
		local s = string.lower(input.stance)
		s = string.match(s, "^%s*(.-)%s*$") or ""
		if s == "stand" or s == "crouch" or s == "prone" then
			requested = s
		end
	elseif input.prone == true then
		requested = "prone"
	elseif input.crouch == true then
		requested = "crouch"
	elseif input.crouch == false and input.prone == false then
		requested = "stand"
	end
	if not climbing and state.ended == nil and requested ~= nil
		and (state.mode == "ground" or state.mode == "air" or state.mode == "crouch" or state.mode == "prone") then
		local target = requested
		if target == "crouch" and not CFG.crouch.on then
			target = "stand"
		elseif target == "prone" and not CFG.prone.on then
			target = "stand"
		end
		state.stance = target
		if target == "crouch" or target == "prone" then
			state.mode = target
			state.height = CFG[target].height
			state.boosting = false
		else
			if state.mode == "crouch" or state.mode == "prone" then
				state.mode = if grounded then "ground" else "air"
			end
			state.height = 0
		end
	end
	if not climbing and (state.mode == "crouch" or state.mode == "prone") then
		local S = CFG[state.mode]
		if not S.on then
			state.mode = if grounded then "ground" else "air"
			state.height = 0
			state.stance = "stand"
		end
	end

	-- starting a move, in priority order: dash, slide, roll
	if state.ended == nil then
		if CFG.dash.on and (state.mode == "ground" or state.mode == "air") and input.dash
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
			and fallSpeed >= CFG.roll.minFall and state.cooldown.roll <= 0 then
			state.mode = "roll"
			state.t = CFG.roll.time
			state.cooldown.roll = CFG.roll.cooldown
		elseif CFG.wallRun.on and state.mode == "air" and not grounded and type(input.wall) == "table"
			and state.speed >= CFG.wallRun.minSpeed and state.cooldown.wallrun <= 0 then
			state.mode = "wallrun"
			state.t = CFG.wallRun.time
			state.height = 0
		end
	end

	local planSpeed = state.speed
	local planLift = lift
	local planHeight = state.height
	local planStance = "stand"
	local planStamina = 0
	local planClimbPhase = nil
	local planForward = 0
	local jumpAllowed = grounded or (state.mode == "slide" and CFG.slideJump.on)

	if climbing then
		local C = CFG.climb
		planSpeed = C.speed
		planLift = if state.mode == "climb" then C.speed else 0
		planHeight = 0
		planStamina = C.stamina
		planClimbPhase = state.mode
		if state.mode == "mantle" then
			if type(state.climbTop) ~= "number" and type(state.climbTop) ~= "string" then state.climbTop = nil end; if type(state.climbDistance) ~= "number" and type(state.climbDistance) ~= "string" then state.climbDistance = nil end
			local top = tonumber(state.climbTop) or 0
			local climbRise = math.min(top, C.speed * C.climbTime)
			local remaining = math.max(0, top - climbRise)
			planLift = remaining / C.mantleTime
			planForward = (tonumber(state.climbDistance) or 0) / C.mantleTime
		end
		jumpAllowed = false
		state.speed = planSpeed
	elseif state.mode == "crouch" or state.mode == "prone" then
		local S = CFG[state.mode]
		planSpeed = S.speed
		planLift = 0
		planHeight = S.height
		planStance = state.mode
		planStamina = S.stamina
		state.speed = planSpeed
		state.height = planHeight
	else
		if state.boosting and (state.mode == "ground" or state.mode == "air") then
			state.speed = math.max(state.speed, CFG.boost.top)
		end
		state.speed = clampSpeed(state.speed)
		planSpeed = state.speed
		planHeight = state.height
	end

	return {
		mode = state.mode,
		speed = planSpeed,
		dir = state.dir,
		lift = planLift,
		height = planHeight,
		jump = jumpOut,
		allowedJump = jumpAllowed,
		ended = state.ended,
		stance = planStance,
		stamina = planStamina,
		staminaScale = planStamina,
		stanceHeight = if planStance ~= "stand" then planHeight else 0,
		climbPhase = planClimbPhase,
		climbLeft = if planClimbPhase then state.t else nil,
		climbTop = if planClimbPhase then state.climbTop else nil,
		climbForward = planForward,
		vaultHeight = if state.mode == "vault" then state.vaultHeight else nil,
	}
end

return Parkour
