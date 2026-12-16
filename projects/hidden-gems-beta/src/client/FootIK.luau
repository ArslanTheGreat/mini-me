--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/FootIK
-- R6 only. The R6 rig has one block per leg (`Left Leg`, `Right Leg`) and no separate upper leg, lower leg or
-- foot part, so the two-part foot IK chain does not exist here. The pure stair maths is kept for its numbers
-- and tests, and `start` reports that the R6 rig has no foot IK chain.

local FootIK = {}

FootIK.RAY = 6.0
FootIK.TOLERANCE = 0.05
FootIK.STEP_UP = 1.20
FootIK.STEP_DOWN = 0.80
FootIK.SOLE = 0.15
FootIK.FADE = 0.12

FootIK.LEGS = {
	{ name = "Left", part = "Left Leg" },
	{ name = "Right", part = "Right Leg" },
}

-- The two raises at the mine mouth, kept here because they are what the clip shows and what the tests use.
FootIK.STAIR_RISES = { 1.00, 1.14 }

local states = {}
FootIK.states = states

-- Pure maths, no instances: what the foot should do over ground at `groundY`.
function FootIK.plan(restY: number, groundY, sole: number?)
	local s = sole or FootIK.SOLE
	if groundY == nil then
		return nil, "no ground"
	end
	local delta = (groundY + s) - restY
	if math.abs(delta) <= FootIK.TOLERANCE then
		return nil, "flat"
	end
	if delta > FootIK.STEP_UP then
		return nil, "too high"
	end
	if delta < -FootIK.STEP_DOWN then
		return nil, "too low"
	end
	return delta, nil
end

function FootIK.targetFor(foot: Vector3, delta: number): Vector3
	return Vector3.new(foot.X, foot.Y + delta, foot.Z)
end

function FootIK.start(character)
	if not character then
		return nil, "no character"
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid or humanoid.RigType ~= Enum.HumanoidRigType.R6 then
		return nil, "not the R6 rig"
	end
	return nil, "R6 rig: one part per leg, no foot IK chain"
end

function FootIK.step(_state, _leg, _dt: number): boolean
	return false
end

function FootIK.stop(character)
	local state = character and states[character]
	if not state then
		return false
	end
	states[character] = nil
	if state.connection then
		state.connection:Disconnect()
	end
	return true
end

return FootIK
