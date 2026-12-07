--!strict
-- Builds Sound instances from SoundAssets, so the server, the client and the inspector share
-- one creation path instead of each hand-tuning volume and rolloff.

local SoundAssets = require(script.Parent:WaitForChild("SoundAssets"))

local Sfx = {}

-- A positional 3D cue parented to a part (a vein core, the pickaxe pad).
function Sfx.make(parent: Instance, name: string): Sound
	local cue = SoundAssets.cue(name)
	local sound = Instance.new("Sound")
	sound.Name = name
	sound.SoundId = cue.id
	sound.Volume = cue.volume
	sound.PlaybackSpeed = cue.speed
	sound.RollOffMode = Enum.RollOffMode.InverseTapered
	sound.RollOffMinDistance = 8
	if cue.maxDistance ~= nil then
		sound.RollOffMaxDistance = cue.maxDistance
	end
	sound.Parent = parent
	return sound
end

-- A non-positional cue for one client's own UI (parent it to SoundService).
function Sfx.make_local(parent: Instance, name: string): Sound
	local sound = Sfx.make(parent, name)
	sound.RollOffMode = Enum.RollOffMode.Inverse
	sound.RollOffMaxDistance = 10000
	return sound
end

return Sfx
