--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/FootIK
-- Pass 162: foot planting on stairs, step 3 of the owner's order.
--
-- WHY IKCONTROL AND NOTHING ELSE
--   Pass 157 and 158 measured the joints: with Avatar Joint Upgrade on, `C0`/`C1`/`Part0`/`Part1` on the
--   `AnimationConstraint` joints are read-only, a write to the constraint's `Transform` is not kept, and a
--   `Motor6D` built beside it moved a limb 0.01 studs. `PickaxeIK` is the one mover proven on this rig: one
--   `IKControl`, Type `Transform`, one per chain. This file copies that shape exactly - one target part, one
--   `Attachment`, one `IKControl` per leg - because the same measurements apply to the legs.
--
-- WHAT IT DOES
--   For each leg it casts a ray straight down under the foot from the hip's height. Where the ray hits within
--   reach, the target moves to that point plus the sole's thickness, so the sole sits ON the tread: not
--   through it, not above it.
--   The hips are never moved, so the humanoid keeps the height it chose and only the feet move. Where the ground
--   is too far up or too far down, or there is no ground, the foot stays where the animation left it - no
--   stretched leg.
--
-- ZERO COST ON FLAT GROUND
--   If the ground is within `TOLERANCE` of where the foot already is, nothing is written at all: no target move,
--   no weight change once it is already 0. The town is flat, so the cost there is nothing.
--
-- THE NUMBERS (the doc carries them too: docs/FOOT-IK.md)
--   RAY 6.0 studs - straight down under the foot from the hip's height, so it reaches the tread on a stair
--   TOLERANCE 0.05 studs - inside this the ground counts as flat and nothing is written
--   STEP_UP 1.20 studs - the highest rise a foot will take; the mine mouth's two rises are 1.00 and 1.14
--   STEP_DOWN 0.80 studs - the deepest drop a foot will follow down; past it the foot waits for the body
--   SOLE 0.15 studs - the fallback sole thickness; the real one is measured from the foot part at start
--   FADE 0.12 s - the weight ramps in and out over this, so a step does not snap

local FootIK = {}

FootIK.RAY = 6.0
FootIK.TOLERANCE = 0.05
FootIK.STEP_UP = 1.20
FootIK.STEP_DOWN = 0.80
FootIK.SOLE = 0.15
FootIK.FADE = 0.12

-- One control per R6 chain, left then right: Torso -> Left Leg / Right Leg through the R6 hip Motor6D.
FootIK.LEGS = {
	{ name = "Left", part = "Left Leg", joint = "Left Hip" },
	{ name = "Right", part = "Right Leg", joint = "Right Hip" },
}

-- The two raises at the mine mouth, kept here because they are what the clip shows and what the tests use.
FootIK.STAIR_RISES = { 1.00, 1.14 }

local states = {}
FootIK.states = states

-- Humanoid states where the foot must let go of the ground instead of staying planted.
local AIR_STATES = {
	Jumping = true,
	Freefall = true,
	Climbing = true,
	Swimming = true,
	Dead = true,
}

function FootIK.airborne(stateName: any): boolean
	return AIR_STATES[tostring(stateName)] == true
end

-- A planted foot already sits at its target when the next frame reads it, so plan sees "flat". That
-- means stay planted, not let go, unless the body is airborne or the bar is empty.
function FootIK.planted(weight: number, reason: string?, airborne: boolean): boolean
	if type(weight) ~= "number" or weight ~= weight or math.abs(weight) == math.huge then
		weight = 0
	end
	if type(airborne) ~= "boolean" then airborne = true end
	return weight > 0 and reason == "flat" and not airborne
end

-- Pure maths, no instances: what the foot should do over ground at `groundY`.
--   restY   - where the foot's centre is now
--   groundY - the ray hit, or nil when it missed
--   sole    - half the foot's thickness, so the sole, not the centre, meets the tread
-- Returns `delta, nil` when the foot should move, or `nil, reason` when it should stay.
function FootIK.plan(restY: number, groundY, sole: number?)
	local s = sole or FootIK.SOLE
	if type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or s < 0 then s = FootIK.SOLE end
	if type(restY) ~= "number" or restY ~= restY or math.abs(restY) == math.huge then
		return nil, "bad numbers"
	end
	if groundY == nil then
		return nil, "no ground"
	end
	if type(groundY) ~= "number" or groundY ~= groundY or math.abs(groundY) == math.huge then
		return nil, "bad numbers"
	end
	local delta = (groundY + s) - restY
	if delta ~= delta or math.abs(delta) == math.huge then return nil, "bad numbers" end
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

-- The target's place for a foot at `foot` over that ground: only the height changes, so the foot keeps the
-- animation's sideways place and does not slide along the tread.
function FootIK.targetFor(foot: Vector3, delta: number): Vector3
	if type(foot) ~= "userdata" and type(foot) ~= "table" then foot = Vector3.zero end
	local fx, fy, fz = foot.X, foot.Y, foot.Z
	if type(fx) ~= "number" and type(fx) ~= "string" then fx = 0 end; if type(fy) ~= "number" and type(fy) ~= "string" then fy = 0 end; if type(fz) ~= "number" and type(fz) ~= "string" then fz = 0 end; fx, fy, fz = tonumber(fx) or 0, tonumber(fy) or 0, tonumber(fz) or 0
	if fx ~= fx or fy ~= fy or fz ~= fz or math.abs(fx) == math.huge or math.abs(fy) == math.huge or math.abs(fz) == math.huge then
		fx, fy, fz = 0, 0, 0
	end
	if type(delta) ~= "number" and type(delta) ~= "string" then delta = 0 end; local d = tonumber(delta) or 0; if d ~= d or math.abs(d) == math.huge then d = 0 end
	return Vector3.new(fx, fy + d, fz)
end

local function rayFilter(character)
	if typeof(character) ~= "Instance" then return {} end
	local filter = {}
	for _, part in ipairs(character:GetDescendants()) do
		if part:IsA("BasePart") then
			table.insert(filter, part)
		end
	end
	return filter
end

-- One frame for one leg: the plan, the target, and the weight. Returns true when it wrote something.
function FootIK.step(state, leg, dt: number): boolean
	if type(state) ~= "table" then return false end
	if type(leg) ~= "table" then return false end
	if type(leg.name) ~= "string" then return false end
	local root = state.root
	local foot = state[leg.name .. "Foot"]
	local torso = state.torso
	if typeof(root) ~= "Instance" or typeof(foot) ~= "Instance" or typeof(torso) ~= "Instance" then return false end
	if not (root and foot and torso and foot.Parent and torso.Parent) then
		return false
	end
	if not (root:IsA("BasePart") and foot:IsA("BasePart") and torso:IsA("BasePart")) then
		return false
	end
	local control = state[leg.name .. "Control"]
	local target = state[leg.name .. "Target"]
	local attachment = state[leg.name .. "Attachment"]
	if not (control and target and attachment) then
		return false
	end
	if typeof(control) ~= "Instance" or typeof(target) ~= "Instance" or typeof(attachment) ~= "Instance" then return false end

	local from = root.Position
	local to = foot.Position
	if from.X ~= from.X or from.Y ~= from.Y or from.Z ~= from.Z or math.abs(from.X) == math.huge or math.abs(from.Y) == math.huge or math.abs(from.Z) == math.huge then return false end
	if to.X ~= to.X or to.Y ~= to.Y or to.Z ~= to.Z or math.abs(to.X) == math.huge or math.abs(to.Y) == math.huge or math.abs(to.Z) == math.huge then return false end
	-- A lowered stance can put the root below the next stair tread; start at least one step-up above the
	-- foot so the tread over the foot is still sampled instead of the lower floor under it.
	if to.Y + FootIK.STEP_UP > from.Y then
		from = Vector3.new(from.X, to.Y + FootIK.STEP_UP, from.Z)
	end
	local length = FootIK.RAY
	-- Straight down under the foot, not with the hip-to-foot angle: the old ray passed the foot and sampled
	-- the slope or the next stair tread, so the lift came from a different tread.
	local origin = Vector3.new(to.X, from.Y, to.Z)
	local dir = Vector3.new(0, -1, 0)

	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	if type(state.filter) ~= "table" then state.filter = {} end
	local safeFilter = {}
	for _, item in ipairs(state.filter) do
		if typeof(item) == "Instance" then
			table.insert(safeFilter, item)
		end
	end
	state.filter = safeFilter
	params.FilterDescendantsInstances = if type(state.filter) == "table" then state.filter else {} end
	params.IgnoreWater = true
	params.RespectCanCollide = true
	local hit = workspace:Raycast(origin, dir * length, params)

	local sole = state[leg.name .. "Sole"]; if type(sole) ~= "number" or sole ~= sole or math.abs(sole) == math.huge then sole = FootIK.SOLE end
	local groundY = hit and hit.Position.Y or nil
	local delta, reason = FootIK.plan(to.Y, groundY, sole)
	if type(state[leg.name .. "Weight"]) ~= "number" and type(state[leg.name .. "Weight"]) ~= "string" then state[leg.name .. "Weight"] = 0 end; local weightNow = tonumber(state[leg.name .. "Weight"]) or 0; if weightNow ~= weightNow or math.abs(weightNow) == math.huge then weightNow = 0 end; state[leg.name .. "Weight"] = weightNow
	weightNow = math.clamp(weightNow, 0, 1); state[leg.name .. "Weight"] = weightNow
	if state.humanoid ~= nil and typeof(state.humanoid) ~= "Instance" then state.humanoid = nil end
	local airborne = state.humanoid ~= nil and FootIK.airborne(state.humanoid:GetState())
	if airborne then
		-- Jumping, falling, climbing, swimming or dead: do not plant a foot on the ground.
		delta = nil
	elseif delta == nil and groundY ~= nil and FootIK.planted(weightNow, reason, airborne) then
		-- Stay planted: keep the target on the ground under the foot instead of flicking off for a frame.
		delta = (groundY + sole) - to.Y
	end

	local wanted = if delta then 1 else 0
	if wanted == 1 then
		local place = FootIK.targetFor(to, delta)
		target.CFrame = CFrame.new(place) * (foot.CFrame - foot.CFrame.Position)
	elseif wanted == state[leg.name .. "Weight"] and state[leg.name .. "Weight"] == 0 then
		-- flat ground and already asleep: write nothing at all
		return false
	else
		-- fading out: follow the animated foot instead of holding the old step target
		target.CFrame = foot.CFrame
	end

	-- the fade, so a step eases in and out instead of snapping
	local weight = state[leg.name .. "Weight"]
	if type(dt) ~= "number" and type(dt) ~= "string" then dt = 0 end; local stepDt = tonumber(dt) or 0; if stepDt ~= stepDt or math.abs(stepDt) == math.huge or stepDt < 0 then stepDt = 0 end
	local rate = if FootIK.FADE > 0 then stepDt / FootIK.FADE else 1
	if wanted > weight then
		weight = math.min(wanted, weight + rate)
	elseif wanted < weight then
		weight = math.max(wanted, weight - rate)
	end
	if weight ~= state[leg.name .. "Weight"] then
		control.Weight = weight
		state[leg.name .. "Weight"] = weight
	end
	control.Enabled = weight > 0
	return true
end

-- Turn foot planting on for one character. This is the one call the client makes.
function FootIK.start(character)
	if not character then
		return nil, "no character"
	end
	if typeof(character) ~= "Instance" then return nil, "no character" end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local root = character:FindFirstChild("HumanoidRootPart")
	local torso = character:FindFirstChild("Torso")
	if not (humanoid and root and torso) or not root:IsA("BasePart") or not torso:IsA("BasePart") then
		return nil, "no rig"
	end
	if humanoid.RigType ~= Enum.HumanoidRigType.R6 then
		return nil, "not R6"
	end
	if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health then
		return nil, "dead"
	end
	if math.abs(humanoid.Health) == math.huge then
		return nil, "dead"
	end
	if humanoid.Health <= 0 then
		return nil, "dead"
	end
	FootIK.stop(character)

	local state = { character = character, humanoid = humanoid, root = root, torso = torso, filter = rayFilter(character) }
	-- Register the state before building legs, so a failure part-way destroys every target and control
	-- already made instead of leaving them in workspace and on the Humanoid.
	states[character] = state
	for _, leg in ipairs(FootIK.LEGS) do
		local foot = character:FindFirstChild(leg.part)
		local joint = torso:FindFirstChild(leg.joint)
		if not (foot and foot:IsA("BasePart") and joint and joint:IsA("Motor6D")) then
			FootIK.stop(character)
			return nil, "no " .. leg.name .. " leg"
		end
		state[leg.name .. "Foot"] = foot
		local soleNow = foot.Size.Y; if type(soleNow) ~= "number" or soleNow ~= soleNow or math.abs(soleNow) == math.huge or soleNow <= 0 then soleNow = FootIK.SOLE * 2 end; state[leg.name .. "Sole"] = soleNow * 0.5

		local target = Instance.new("Part")
		target.Name = "HG_FootTarget" .. leg.name
		target.Anchored = true
		target.CanCollide = false
		target.CanQuery = false
		target.CanTouch = false
		target.CastShadow = false
		target.Transparency = 1
		target.Size = Vector3.new(0.2, 0.2, 0.2)
		target.CFrame = foot.CFrame
		target.Parent = workspace

		local attachment = Instance.new("Attachment")
		attachment.Name = "HG_FootTarget" .. leg.name
		attachment.Parent = target

		local control = Instance.new("IKControl")
		control.Name = "HG_FootIK" .. leg.name
		control.Type = Enum.IKControlType.Transform
		control.ChainRoot = torso
		control.EndEffector = foot
		control.Target = attachment
		control.Weight = 0
		control.SmoothTime = 0
		control.Enabled = false
		control.Parent = humanoid

		state[leg.name .. "Target"] = target
		state[leg.name .. "Attachment"] = attachment
		state[leg.name .. "Control"] = control
		state[leg.name .. "Weight"] = 0
	end

	state.connection = game:GetService("RunService").Heartbeat:Connect(function(dt)
		if not state.root.Parent or not state.humanoid.Parent or type(state.humanoid.Health) ~= "number" or state.humanoid.Health ~= state.humanoid.Health or math.abs(state.humanoid.Health) == math.huge or state.humanoid.Health <= 0 then
			FootIK.stop(character)
			return
		end
		for _, leg in ipairs(FootIK.LEGS) do
			FootIK.step(state, leg, dt)
		end
	end)
	return state
end

-- Turn it off and leave nothing behind: no target, no attachment, no control, no connection.
function FootIK.stop(character)
	if typeof(character) ~= "Instance" then return false end
	local state = character and states[character]
	if not state then
		return false
	end
	states[character] = nil
	if state.connection then
		state.connection:Disconnect()
	end
	for _, leg in ipairs(FootIK.LEGS) do
		local control = state[leg.name .. "Control"]
		if control then
			control.Enabled = false
			control:Destroy()
		end
		local target = state[leg.name .. "Target"]
		if target then
			target:Destroy()
		end
	end
	return true
end

return FootIK
