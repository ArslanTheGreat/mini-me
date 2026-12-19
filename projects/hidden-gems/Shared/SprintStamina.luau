--!strict
-- ReplicatedStorage/Shared/SprintStamina
-- PASS 333: SPRINT STAMINA. The numbers from Master's item 3:
--   * 8.0 s of sprint drains the bar from full to empty.
--   * At empty the player is forced to walk 18 and cannot sprint again until the bar is full.
--   * After a 0.6 s pause with no sprint, the bar refills over 6.0 s.
--   * Walk 18, sprint 26 and the sprint burst are unchanged; this module only owns the bar value.
--
-- Pure Luau: no Roblox globals, no camera, no part and no Walker write. PlayerMoves calls `step`
-- once per Heartbeat and the new client/SprintBar.luau reads the published attributes.

local SprintStamina = {}

SprintStamina.CONFIG = {
	sprintSeconds = 8.0,
	refillSeconds = 6.0,
	pauseSeconds = 0.6,
	walkSpeed = 18,
	sprintSpeed = 26,
}

function SprintStamina.new()
	return {
		value = 1.0, -- 0..1 of the bar
		pause = 0.0, -- seconds since the last sprint frame
		exhausted = false, -- true from empty until the bar is full again
		sprinting = false, -- true on the last frame that was allowed to sprint
	}
end

function SprintStamina.reset(state)
	if type(state) ~= "table" then return state end
	state.value = 1.0
	state.pause = 0.0
	state.exhausted = false
	state.sprinting = false
	return state
end

-- One frame. `wantsSprint` is true only when the player asks for sprint and the direction allows it.
-- Returns true when this frame is a sprint frame; false means the player must walk 18 this frame.
function SprintStamina.step(state, wantsSprint: boolean, dt: number): boolean
	if type(state) ~= "table" then return false end
	local C = SprintStamina.CONFIG
	if type(dt) ~= "number" and type(dt) ~= "string" then dt = 0 end; dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end
	if type(state.value) ~= "number" and type(state.value) ~= "string" then state.value = 0 end; state.value = tonumber(state.value) or 0; if state.value ~= state.value or math.abs(state.value) == math.huge then state.value = 0 end; if state.value < 0 then state.value = 0 end
	if state.value > 1 then state.value = 1 end
	if type(state.pause) ~= "number" and type(state.pause) ~= "string" then state.pause = 0 end; state.pause = tonumber(state.pause) or 0; if state.pause ~= state.pause or math.abs(state.pause) == math.huge then state.pause = 0 end; if state.pause < 0 then state.pause = 0 end
	if type(state.exhausted) ~= "boolean" then state.exhausted = false end

	if wantsSprint == true and not state.exhausted and state.value > 0 then
		state.sprinting = true
		state.pause = 0.0
		state.value = math.max(0, state.value - dt / C.sprintSeconds)
		-- Small epsilon keeps 480 frames at 60 fps (8.0 s) exactly empty despite float rounding.
		if state.value <= 1e-6 then
			state.value = 0.0
			state.exhausted = true
		end
		return true
	end

	state.sprinting = false
	state.pause += dt
	local spare = state.pause - C.pauseSeconds
	if spare > 0 then
		local refillDt = math.min(dt, spare)
		state.value = math.min(1.0, state.value + refillDt / C.refillSeconds)
		if state.value >= 1.0 - 1e-9 then
			state.value = 1.0
			state.exhausted = false
		end
	end
	return false
end

-- ITEM 5: CLIMB AND STANCE STAMINA. One frame of a non-sprint action drains at `multiplier` times the sprint
-- rate (climb 1.25, crouch 0.5, prone 0.75). The sprint numbers above do not move: a full bar is still 8.0 s
-- of sprint, so 1.25x lasts 6.4 s, 0.5x lasts 16 s and 0.75x lasts 10.67 s. A held action keeps the pause at 0
-- and never refills; when it stops, normal `step` refills after the same 0.6 s pause. Empty sets the same
-- exhausted lock, so a non-sprint drain cannot be used to skip the walk-until-full rule.
function SprintStamina.spend(state: any, dt: number, multiplier: number): boolean
	if type(state) ~= "table" then return false end
	local C = SprintStamina.CONFIG
	if type(dt) ~= "number" and type(dt) ~= "string" then dt = 0 end; dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end
	if type(multiplier) ~= "number" and type(multiplier) ~= "string" then multiplier = 0 end; local scale = tonumber(multiplier) or 0; if scale ~= scale or math.abs(scale) == math.huge or scale < 0 then scale = 0 end
	if type(state.value) ~= "number" and type(state.value) ~= "string" then state.value = 0 end; state.value = tonumber(state.value) or 0; if state.value ~= state.value or math.abs(state.value) == math.huge or state.value < 0 then state.value = 0 end
	if state.value > 1 then state.value = 1 end
	if type(state.exhausted) ~= "boolean" then state.exhausted = false end
	state.sprinting = false
	if scale <= 0 then
		return false
	end
	state.pause = 0.0
	if state.value > 0 then
		state.value = math.max(0, state.value - (dt / C.sprintSeconds) * scale)
		if state.value <= 1e-6 then
			state.value = 0.0
			state.exhausted = true
		end
	else
		state.value = 0.0
		state.exhausted = true
	end
	return true
end

SprintStamina.stepCost = SprintStamina.spend

function SprintStamina.seconds(state: any): number
	if type(state) == "table" and type(state.value) ~= "number" and type(state.value) ~= "string" then state.value = 0 end
	if type(state) == "table" then local rawValue = tonumber(state.value) or 0; if rawValue ~= rawValue or math.abs(rawValue) == math.huge or rawValue < 0 then state.value = 0 end end
	local v = if type(state) == "table" then tonumber(state.value) or 0 else 0; if v ~= v or math.abs(v) == math.huge then v = 0 end; return v * SprintStamina.CONFIG.sprintSeconds
end

return SprintStamina
