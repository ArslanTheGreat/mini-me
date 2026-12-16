--!nonstrict
-- ReplicatedStorage/Shared/StancePose
-- Plain numbers for the stock R6 and R15 crouch and prone poses. No Roblox globals here: the client
-- runner applies these rows to the rig joints and to Humanoid.HipHeight, and the tests read the same rows.
--
-- The R6 body has rigid 2-stud legs, so lowering it alone would bury the legs in the floor. Crouch
-- lowers the root with HipHeight and pulls both hips forward/up so the feet stay clear; prone lays the
-- whole torso flat at 90 degrees with the legs trailing back. Every row is zero for stand, so stand
-- restores the exact stock rest pose.
--
-- R15 uses the same stance numbers on its AnimationConstraint joints (Root, Neck, LeftHip, RightHip,
-- LeftKnee, RightKnee). Its two-part legs also bend the knees back in a crouch so the feet stay near
-- the floor; R6 never reads the R15 rows.

local StancePose = {}

-- R6 rest geometry in studs: root/torso centre 3.0 above the floor, torso and head 2/1 high,
-- 1 deep, legs 2 long centred 1 below each hip joint.
StancePose.R6 = {
	rootRestY = 3.0,
	torsoHalfHeight = 1.0,
	torsoHalfDepth = 0.5,
	neckHeight = 1.0,
	headCenterOffset = 0.5,
	headHalfHeight = 0.5,
	headHalfDepth = 0.5,
	hipY = -1.0,
	legHalfLength = 1.0,
	legHalfDepth = 0.5,
}
StancePose.REST_HEIGHT = 5.0

-- hipOffset: added to the captured HipHeight when this stance is active (stand restores the
--             captured value).
-- torsoPitch: degrees the torso tips forward around RootJoint (R6) or Root (R15).
-- hipBend: degrees both hips pull the legs forward/up.
-- neckPitch: degrees the head counters the torso pitch so a crouched head stays readable.
StancePose.STANCES = {
	stand = { hipOffset = 0, torsoPitch = 0, hipBend = 0, neckPitch = 0 },
	crouch = { hipOffset = -1.45, torsoPitch = 12, hipBend = 105, neckPitch = 8 },
	prone = { hipOffset = -2.30, torsoPitch = 90, hipBend = 0, neckPitch = 0 },
}

-- R15 rows. kneeBend is degrees each knee folds backward so a lowered body keeps its feet near the floor.
StancePose.R15_STANCES = {
	stand = { kneeBend = 0 },
	crouch = { kneeBend = 140 },
	prone = { kneeBend = 0 },
}

StancePose.ORDER = { "stand", "crouch", "prone" }

function StancePose.normalize(name): string
	if type(name) ~= "string" then
		return "stand"
	end
	local key = string.lower(name)
	if key == "crouch" or key == "prone" then
		return key
	end
	return "stand"
end

function StancePose.get(name)
	local key = StancePose.normalize(name)
	return StancePose.STANCES[key]
end

function StancePose.getR15(name)
	local key = StancePose.normalize(name)
	return StancePose.R15_STANCES[key]
end

-- The visible height of one stance in studs, from the floor to the top of the head, plus the root,
-- torso, hip and feet heights for a proof read. Pure maths, so a test can run it without Roblox.
function StancePose.metrics(name)
	local key = StancePose.normalize(name)
	local row = StancePose.STANCES[key]
	local R6 = StancePose.R6
	local pitch = math.rad(row.torsoPitch)
	local neck = math.rad(row.neckPitch)
	local hipBend = math.rad(row.hipBend)

	local rootY = R6.rootRestY + row.hipOffset
	local torsoY = rootY
	local torsoHalf = R6.torsoHalfHeight * math.cos(pitch) + R6.torsoHalfDepth * math.sin(pitch)
	local torsoBottom = torsoY - torsoHalf

	local neckY = torsoY + R6.neckHeight * math.cos(pitch)
	-- The head counters the torso tilt by neckPitch, never past level.
	local headPitch = math.max(0, pitch - neck)
	local headY = neckY + R6.headCenterOffset * math.cos(headPitch)
	local headHalf = R6.headHalfHeight * math.cos(headPitch) + R6.headHalfDepth * math.sin(headPitch)
	local height = headY + headHalf

	-- Hip joint height in world space, then the rigid leg swung by hipBend around it.
	local hipY = torsoY + R6.hipY * math.cos(pitch)
	local legPitch = hipBend - pitch
	local legDirY = -math.cos(legPitch)
	local legDirZ = -math.sin(legPitch)
	local legCenterY = hipY + R6.legHalfLength * legDirY
	local legHalf = R6.legHalfLength * math.abs(legDirY) + R6.legHalfDepth * math.abs(legDirZ)
	local legBottom = legCenterY - legHalf

	return {
		stance = key,
		hipOffset = row.hipOffset,
		rootY = rootY,
		torsoY = torsoY,
		headY = headY,
		height = height,
		torsoBottom = torsoBottom,
		hipBottom = hipY,
		legBottom = legBottom,
		torsoPitch = row.torsoPitch,
		hipBend = row.hipBend,
		neckPitch = row.neckPitch,
	}
end

return StancePose
