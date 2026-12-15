--!nonstrict
-- ReplicatedStorage/Shared/PickaxeMotorChain
-- Pass 159: the arm the rig will actually move.
--
-- WHY THIS EXISTS
--   The character's limb joints are `AnimationConstraint`s with `IsKinematic = true` and `MaxForce = 0`. Measured
--   on pass 157 and 158: a script write to their `Transform` is not kept (the hand moved 0.02 studs with every
--   track stopped), and a keyframe sequence built from our keys loads at 0.000 s. So the clip had no way in.
--   `Motor6D` is the joint the engine does take: a 60 degree write on one moves the hand 1.24 studs, and the
--   character still walks at its measured 1.19 studs in 1.5 s.
--
-- WHAT IT DOES
--   For the length of one swing it adds a `Motor6D` beside each `AnimationConstraint` it needs - right shoulder,
--   right elbow, waist - and switches those constraints off. The motors carry the arm, driven by
--   `Shared/PickaxeClip`; when the swing ends the last pose blends back to the neutral over two frames, the motors
--   are destroyed and the constraints are switched on again with the `Enabled` they had before. Walking and the
--   idle never leave the constraints, so nothing here touches `LocomotionSet`.
--
-- THE NEUTRAL
--   The pose the rig holds when the swing starts is the pose it returns to: each motor's `C0` is the constraint's
--   rest offset times that live transform, and the clip is applied as `base:Inverse() * target * base`. At the
--   clip's first and last key (all zero) that is the identity, so the arm neither jumps when the motors appear nor
--   when they go.
--
-- NO ORPHANS
--   `attach` clears first, so a motor left by an interrupted swing is destroyed before a new one is made, and it
--   switches every constraint it owns back on. `finish` always ends in `clear`. A character that dies, respawns or
--   leaves calls `clear` from the swing driver's own hooks, and the driver finishes any chain older than the clip
--   plus 0.4 s.

local RunService = game:GetService("RunService")

local PickaxeMotorChain = {}

PickaxeMotorChain.JOINTS = {
	{ joint = "RightShoulder", part = "RightUpperArm", parent = "UpperTorso" },
	{ joint = "RightElbow", part = "RightLowerArm", parent = "RightUpperArm" },
	{ joint = "Waist", part = "UpperTorso", parent = "LowerTorso" },
}
PickaxeMotorChain.BLEND_FRAMES = 2

local chains = {}
PickaxeMotorChain.chains = chains

local function motorName(joint: string): string
	return "HG" .. joint .. "Motor"
end

-- The offset the constraint itself uses at rest, so a motor made from it starts exactly where the rig stands.
-- OFF UNTIL IT MOVES THE ARM. Measured on 13 Dec 2026 in Play on this place: a 90 degree write on a Motor6D built
-- beside a disabled AnimationConstraint moves the arm 0.01 studs, and twenty different poses read the same to the
-- decimal. Something in this build rewrites the joint every frame: the value read back 1.57 at the write and 0.63
-- two tenths of a second later. The chain is therefore kept out of the swing until a build is found where it
-- drives the arm; `PickaxeSwing` reads this flag, so turning it on is the whole change.
PickaxeMotorChain.ENABLED = false
PickaxeMotorChain.BLEND_TIME = 2 / 30 -- two frames from the pose the rig stood in to the clip, and back again

-- One frame of the clip, for all three motors. `k` is how much of the clip to show: 0 is the pose the rig held
-- when the swing started, 1 is the clip's own pose. Every joint is one Lerp, and nothing is allocated.
local function writeAll(chain, pose, k: number)
	local written = 0
	for jointName, motor in pairs(chain.motors) do
		local target = pose and pose[jointName]
		if target and motor.Parent then
			motor.Transform = chain.base[jointName]:Lerp(target, k)
			written += 1
		end
	end
	return written
end

local function restOffset(constraint)
	if constraint:IsA("Motor6D") then
		return constraint.C0
	end
	local a0 = constraint.Attachment0
	local a1 = constraint.Attachment1
	if not a0 or not a1 then
		return nil
	end
	return a0.CFrame * a1.CFrame:Inverse()
end

function PickaxeMotorChain.chainOf(character)
	return character and chains[character] or nil
end

-- Take every motor off this character and give the constraints back, whatever state the swing was in.
function PickaxeMotorChain.clear(character)
	if not character then
		return false
	end
	local chain = chains[character]
	if chain then
		for _, motor in pairs(chain.motors) do
			if motor and motor.Parent then
				motor:Destroy()
			end
		end
		if chain.render then
			chain.render:Disconnect()
			chain.render = nil
		end
		for jointName, constraint in pairs(chain.constraints) do
			if constraint and constraint.Parent then
				constraint.Enabled = chain.wasEnabled[jointName] ~= false
			end
		end
		chains[character] = nil
	end
	-- anything left by an interrupted swing, even with no chain in the table
	for _, row in ipairs(PickaxeMotorChain.JOINTS) do
		local parent = character:FindFirstChild(row.parent)
		local motor = parent and parent:FindFirstChild(motorName(row.joint))
		if motor then
			motor:Destroy()
		end
		local child = character:FindFirstChild(row.part)
		local constraint = child and child:FindFirstChild(row.joint)
		if constraint and constraint.Enabled == false then
			constraint.Enabled = true
		end
	end
	return true
end

-- Add the motors. Returns the chain, or nil if the rig is not the one this was measured on.
function PickaxeMotorChain.attach(character)
	if not character then
		return nil
	end
	PickaxeMotorChain.clear(character)
	local chain: any = { motors = {}, constraints = {}, base = {}, wasEnabled = {}, startedAt = os.clock() }
	for _, row in ipairs(PickaxeMotorChain.JOINTS) do
		local child = character:FindFirstChild(row.part)
		local parent = character:FindFirstChild(row.parent)
		local constraint = child and child:FindFirstChild(row.joint)
		if not child or not parent or not constraint then
			PickaxeMotorChain.clear(character)
			return nil
		end
		local rest = restOffset(constraint)
		if not rest then
			PickaxeMotorChain.clear(character)
			return nil
		end
		local base = constraint.Transform
		local motor = Instance.new("Motor6D")
		motor.Name = motorName(row.joint)
		motor.Part0 = parent
		motor.Part1 = child
		motor.C0 = rest
		motor.C1 = CFrame.new()
		motor.Transform = base
		motor.Parent = parent
		chain.base[row.joint] = base
		chain.wasEnabled[row.joint] = constraint.Enabled
		chain.motors[row.joint] = motor
		chain.constraints[row.joint] = constraint
		constraint.Enabled = false
	end
	chains[character] = chain
	-- On the client the arm's own animation track is evaluated late in the frame and would write over the motor,
	-- so the last word each frame is given to PreRender: three writes, only while a swing runs.
	if RunService:IsClient() then
		chain.render = RunService.PreRender:Connect(function()
			if chain.lastPose and not chain.finishing then
				writeAll(chain, chain.lastPose, chain.k or 1)
			end
		end)
	end
	character:SetAttribute("HG_MotorChain", #PickaxeMotorChain.JOINTS)
	return chain
end

-- One frame of the clip. `pose` is a table of joint -> CFrame from PickaxeClip.sampleInto.
function PickaxeMotorChain.apply(chain, pose, elapsed: number?)
	if not chain or chain.finishing then
		return 0
	end
	chain.lastPose = pose
	-- the first two frames fade from the pose the rig stood in into the clip, so the arm does not jump
	local k = 1
	if elapsed and elapsed < PickaxeMotorChain.BLEND_TIME then
		k = math.clamp(elapsed / PickaxeMotorChain.BLEND_TIME, 0, 1)
	end
	chain.k = k
	return writeAll(chain, pose, k)
end

-- Blend the pose the motors hold back to the neutral, then hand the arm to the constraints again.
function PickaxeMotorChain.finish(character, frames: number?)
	local chain = character and chains[character]
	if not chain then
		return false
	end
	if chain.finishing then
		return true
	end
	chain.finishing = true
	local steps = frames or PickaxeMotorChain.BLEND_FRAMES
	task.spawn(function()
		for step = steps, 1, -1 do
			if chains[character] ~= chain then
				return
			end
			chain.k = step / (steps + 1)
			writeAll(chain, chain.lastPose, chain.k)
			RunService.Heartbeat:Wait()
		end
		if chains[character] == chain then
			PickaxeMotorChain.clear(character)
		end
	end)
	return true
end

return PickaxeMotorChain
