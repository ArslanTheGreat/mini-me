--!strict
-- Headless spec: `luau tests/Sfx.spec.luau` from the project root.
-- No Roblox globals; the factory receives fake assets and a fake Sound constructor.

local Sfx = require("../src/shared/Sfx")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

type Cue = { id: string, volume: number, speed: number, maxDistance: number?, loop: boolean? }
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

local assets: { cue: (name: string) -> Cue } = {
	cue = function(name: string): Cue
		if name == "PickaxeSwing" then
			return { id = "swing.wav", volume = 0.42, speed = 0.82, maxDistance = 52 }
		elseif name == "Discovery" then
			return { id = "discovery.wav", volume = 0.55, speed = 1.0 }
		elseif name == "EngineBuggy" then
			return { id = "engine.wav", volume = 0.26, speed = 0.85, maxDistance = 90, loop = true }
		end
		error("unknown fake cue " .. name)
	end,
}

local function fake_sound(): SoundLike
	return {
		Name = "",
		SoundId = "",
		Volume = 0,
		PlaybackSpeed = 1,
		RollOffMode = nil :: any,
		RollOffMinDistance = 0,
		RollOffMaxDistance = 0,
		Looped = true,
		Parent = nil :: any,
	}
end

local positional = Sfx.make(assets, "vein", "PickaxeSwing", fake_sound, "InverseTapered")
check("name is assigned", positional.Name == "PickaxeSwing", positional.Name)
check("path comes from the cue", positional.SoundId == "swing.wav", positional.SoundId)
check("volume comes from the cue", positional.Volume == 0.42, tostring(positional.Volume))
check("speed comes from the cue", positional.PlaybackSpeed == 0.82, tostring(positional.PlaybackSpeed))
check("rolloff mode is injected", positional.RollOffMode == "InverseTapered")
check("min distance is set", positional.RollOffMinDistance == 8, tostring(positional.RollOffMinDistance))
check("max distance comes from the cue", positional.RollOffMaxDistance == 52, tostring(positional.RollOffMaxDistance))
check("one-shot clears loop", positional.Looped == false, tostring(positional.Looped))
check("parent is assigned", positional.Parent == "vein")

local local_sound = Sfx.make_local(assets, "ui", "Discovery", fake_sound)
check("local cue name is assigned", local_sound.Name == "Discovery", local_sound.Name)
check("local cue path is assigned", local_sound.SoundId == "discovery.wav", local_sound.SoundId)
check("local cue has no rolloff mode", local_sound.RollOffMode == nil)
check("local cue does not grow positional distance", local_sound.RollOffMaxDistance == 0)
check("local one-shot clears loop", local_sound.Looped == false, tostring(local_sound.Looped))
check("local cue parent is assigned", local_sound.Parent == "ui")

local engine = Sfx.make(assets, "chassis", "EngineBuggy", fake_sound, "InverseTapered")
check("engine cue loops", engine.Looped == true, tostring(engine.Looped))
check("engine keeps its authored distance", engine.RollOffMaxDistance == 90, tostring(engine.RollOffMaxDistance))

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("sfx spec: %d failed", failures))
end
