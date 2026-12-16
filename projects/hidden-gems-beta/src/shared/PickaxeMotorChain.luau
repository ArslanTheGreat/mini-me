--!nonstrict
-- ReplicatedStorage/Shared/PickaxeMotorChain
-- R6 only. The R6 rig spawns with Motor6D joints, so `PickaxeSwing` writes `Right Shoulder` directly and
-- needs no extra motor chain. This module keeps its API as an inert stub with no extra joints.

local PickaxeMotorChain = {}

PickaxeMotorChain.JOINTS = {}
PickaxeMotorChain.ENABLED = false
PickaxeMotorChain.BLEND_FRAMES = 2
PickaxeMotorChain.BLEND_TIME = 2 / 30

local chains = {}
PickaxeMotorChain.chains = chains

function PickaxeMotorChain.chainOf(character)
	return character and chains[character] or nil
end

function PickaxeMotorChain.clear(_character)
	return true
end

function PickaxeMotorChain.attach(_character)
	return nil
end

function PickaxeMotorChain.apply(_chain, _pose, _elapsed)
	return 0
end

function PickaxeMotorChain.finish(_character, _frames)
	return false
end

return PickaxeMotorChain
