--!strict
-- Builds Sound instances from SoundAssets without touching Roblox globals, so the
-- headless `luau-analyze` gate can type check this shared module.
--
-- The server and client pass in the Sound constructor, the rolloff enum and the
-- SoundAssets table; this module owns the cue lookup and every property assignment, so
-- paths and tuning still have one owner.

type Cue = {
	id: string,
	volume: number,
	speed: number,
	maxDistance: number?,
	loop: boolean?,
}

type Assets = {
	cue: (name: string) -> Cue,
}

type SoundLike = {
	Name: string,
	SoundId: string,
	Volume: number,
	PlaybackSpeed: number,
	RollOffMode: any,
	RollOffMinDistance: number,
	RollOffMaxDistance: number?,
	Looped: boolean,
	Parent: any,
}

type SoundFactory = () -> SoundLike

local Sfx = {}

local function fill(sound: SoundLike, name: string, cue: Cue): ()
	sound.Name = name
	sound.SoundId = cue.id
	sound.Volume = cue.volume
	sound.PlaybackSpeed = cue.speed
	-- One-shot cues explicitly clear the flag so a reused Sound instance cannot inherit
	-- a previous engine's loop state.
	sound.Looped = cue.loop == true
end

function Sfx.make(
	assets: Assets,
	parent: any,
	name: string,
	create_sound: SoundFactory,
	roll_off_mode: any
): SoundLike
	local cue = assets.cue(name)
	local sound = create_sound()
	fill(sound, name, cue)
	sound.RollOffMode = roll_off_mode
	sound.RollOffMinDistance = 8
	if cue.maxDistance ~= nil then
		sound.RollOffMaxDistance = cue.maxDistance
	end
	sound.Parent = parent
	return sound
end

-- A non-positional cue for one client's own UI (parent it to SoundService). It deliberately
-- carries no rolloff state: the 2D path should not pretend to be positional.
function Sfx.make_local(
	assets: Assets,
	parent: any,
	name: string,
	create_sound: SoundFactory
): SoundLike
	local cue = assets.cue(name)
	local sound = create_sound()
	fill(sound, name, cue)
	sound.Parent = parent
	return sound
end

return Sfx
