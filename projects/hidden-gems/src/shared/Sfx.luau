--!strict
-- Builds Sound instances from SoundAssets without touching Roblox globals, so the
-- headless `luau-analyze` gate can type check this shared module.
--
-- The server and client pass in the Sound constructor and the rolloff enum; this module owns the
-- cue lookup and every property assignment, so paths and tuning still have one owner.

type SoundFactory = () -> any

local Sfx = {}

function Sfx.make(assets: any, parent: any, name: string, create_sound: SoundFactory, roll_off_mode: any): any
	local cue = assets.cue(name)
	local sound: any = create_sound()
	sound.Name = name
	sound.SoundId = cue.id
	sound.Volume = cue.volume
	sound.PlaybackSpeed = cue.speed
	sound.RollOffMode = roll_off_mode
	sound.RollOffMinDistance = 8
	if cue.maxDistance ~= nil then
		sound.RollOffMaxDistance = cue.maxDistance
	end
	sound.Parent = parent
	return sound
end

-- A non-positional cue for one client's own UI (parent it to SoundService).
function Sfx.make_local(assets: any, parent: any, name: string, create_sound: SoundFactory, inverse_mode: any): any
	local sound = Sfx.make(assets, parent, name, create_sound, inverse_mode)
	sound.RollOffMaxDistance = 10000
	return sound
end

return Sfx
