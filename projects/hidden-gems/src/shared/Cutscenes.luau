--!strict
-- Pure shot-by-shot cutscene data. The client owns camera tweens and HUD restoration;
-- this module owns durations, framing and FOV so a cutscene can be checked headlessly.

export type Vec = { x: number, y: number, z: number }

export type Shot = {
	duration: number,
	start: Vec,
	lookStart: Vec,
	finish: Vec,
	lookEnd: Vec,
	startFov: number,
	endFov: number,
	easing: string,
	shake: number,
}

export type Scene = {
	id: string,
	title: string,
	skippable: boolean,
	shots: { Shot },
}

local function v(x: number, y: number, z: number): Vec
	return { x = x, y = y, z = z }
end

local SCENES: { Scene } = {
	{
		id = "CinderDescent",
		title = "The Cinder Descent",
		skippable = true,
		shots = {
			-- Ember Shelf's floor top is Y -40 and its ceiling underside is Y -8; these
			-- shots stay inside that shell (z/x within ±78) instead of dipping below the
			-- sealed floor, which would put the first-descent camera under the map.
			{
				duration = 2.4,
				start = v(1200, -14, 74),
				lookStart = v(1200, -36, 0),
				finish = v(1200, -22, 60),
				lookEnd = v(1200, -38, -2),
				startFov = 72,
				endFov = 62,
				easing = "Quad",
				shake = 0.25,
			},
			{
				duration = 1.8,
				start = v(1170, -26, 50),
				lookStart = v(1200, -38, 0),
				finish = v(1188, -30, 32),
				lookEnd = v(1200, -38, -4),
				startFov = 64,
				endFov = 54,
				easing = "Cubic",
				shake = 0.5,
			},
		},
	},
	{
		id = "LavaGolem",
		title = "The Abyssal Warden",
		skippable = true,
		shots = {
			{
				duration = 2.5,
				start = v(1218, -770, 64),
				lookStart = v(1200, -790, 0),
				finish = v(1210, -776, 42),
				lookEnd = v(1200, -790, 0),
				startFov = 70,
				endFov = 64,
				easing = "Quad",
				shake = 0.4,
			},
			{
				duration = 2.8,
				start = v(1168, -784, 28),
				lookStart = v(1200, -790, 0),
				finish = v(1182, -772, 14),
				lookEnd = v(1200, -784, 0),
				startFov = 60,
				endFov = 48,
				easing = "Cubic",
				shake = 1.6,
			},
			{
				duration = 1.8,
				start = v(1234, -776, 18),
				lookStart = v(1200, -786, 0),
				finish = v(1224, -780, 12),
				lookEnd = v(1200, -786, 0),
				startFov = 55,
				endFov = 62,
				easing = "Quad",
				shake = 1.1,
			},
		},
	},
	{
		id = "LegendaryFind",
		title = "A Living Gem",
		skippable = true,
		shots = {
			{
				duration = 1.8,
				start = v(0, 2.4, 12),
				lookStart = v(0, 1.4, 0),
				finish = v(0, 2.8, 7),
				lookEnd = v(0, 1.6, 0),
				startFov = 66,
				endFov = 52,
				easing = "Quad",
				shake = 0.2,
			},
			{
				duration = 1.2,
				start = v(-2.8, 2.2, 6),
				lookStart = v(0, 1.5, 0),
				finish = v(2.8, 2.2, 6),
				lookEnd = v(0, 1.5, 0),
				startFov = 54,
				endFov = 62,
				easing = "Sine",
				shake = 0.1,
			},
		},
	},
}

local BY_ID: { [string]: Scene } = {}
for _, scene in SCENES do
	BY_ID[scene.id] = scene
end

local Cutscenes = {}

function Cutscenes.list(): { Scene }
	return SCENES
end

function Cutscenes.by_id(id: string): Scene?
	return BY_ID[id]
end

function Cutscenes.require(id: string): Scene
	return assert(BY_ID[id], string.format("unknown cutscene %q", id))
end

function Cutscenes.duration(scene: Scene): number
	local total = 0
	for _, shot in scene.shots do
		total += shot.duration
	end
	return total
end

function Cutscenes.validate(): { string }
	local problems: { string } = {}
	local seen: { [string]: boolean } = {}
	for _, scene in SCENES do
		if seen[scene.id] then
			table.insert(problems, "duplicate scene id " .. scene.id)
		end
		seen[scene.id] = true
		if #scene.shots == 0 then
			table.insert(problems, scene.id .. " has no shots")
		end
		if Cutscenes.duration(scene) <= 0 then
			table.insert(problems, scene.id .. " has no duration")
		end
		for index, shot in scene.shots do
			if shot.duration <= 0 then
				table.insert(problems, string.format("%s shot %d has no duration", scene.id, index))
			end
			if shot.startFov <= 0 or shot.endFov <= 0 then
				table.insert(problems, string.format("%s shot %d has an invalid FOV", scene.id, index))
			end
			if shot.shake < 0 then
				table.insert(problems, string.format("%s shot %d has negative shake", scene.id, index))
			end
		end
	end
	return problems
end

return Cutscenes
