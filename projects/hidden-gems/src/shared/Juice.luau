--!strict
-- Pure hit-feel tuning: hit-stop, directional shake, material cues, light life and
-- pitch variation. The server/client apply these values; tests keep them in bounds.

local Juice = {}

export type Shake = {
	amplitude: number,
	duration: number,
	frequency: number,
}

function Juice.hitstop(toolPower: number): number
	-- 20ms at starter power, capped at 34ms so mobile frames are not swallowed whole.
	return math.clamp(0.018 + math.max(0, toolPower) * 0.0025, 0.018, 0.034)
end

function Juice.shake(power: number, rarity: string): Shake
	local rarityBoost = if rarity == "Legendary" then 1.8 elseif rarity == "Epic" then 1.35 elseif rarity == "Rare" then 1.1 else 1
	local amplitude = math.clamp(0.08 + math.max(0, power) * 0.035, 0.08, 0.65) * rarityBoost
	return {
		amplitude = amplitude,
		duration = math.clamp(0.12 + amplitude * 0.16, 0.12, 0.3),
		frequency = 24 + rarityBoost * 4,
	}
end

-- Deterministic 0.9..1.1 pitch from an integer strike counter. No Random.new in the
-- pure layer, so the same hit feels the same in a recording and a replay.
function Juice.pitch(seed: number): number
	local value = math.abs(math.floor(seed)) % 21
	return 0.9 + value / 100
end

function Juice.material_cue(material: string): string
	local normal = string.lower(material)
	if string.find(normal, "gem") or string.find(normal, "crystal") or string.find(normal, "glass") then
		return "Glass"
	elseif string.find(normal, "metal") or string.find(normal, "iron") or string.find(normal, "copper") then
		return "Metal"
	elseif string.find(normal, "volcan") or string.find(normal, "magma") or string.find(normal, "obsidian") then
		return "VolcanicGlass"
	end
	return "Stone"
end

function Juice.light_lifetime(rarity: string): number
	if rarity == "Legendary" then
		return 0.26
	elseif rarity == "Epic" then
		return 0.2
	end
	return 0.15
end

function Juice.debris_count(power: number): number
	return math.clamp(math.floor(5 + power * 3), 5, 20)
end

function Juice.flash_size(power: number): number
	return math.clamp(1.05 + power * 0.02, 1.05, 1.35)
end

return Juice
