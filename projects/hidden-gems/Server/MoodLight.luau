--!strict
-- MoodLight: the map sits in a dim, hazy look; only gems, shards and effects stay bright.
-- Master, 17 Dec 2026: "less bright stuff ... the whites really be bright lights ... the gems cant be
-- bright thats cool but not areas and shit".
--
-- Runs once at boot, after the look pass. It never writes the Lighting service and never moves or
-- deletes a part. It only tones what is already in the workspace:
--   * a map part above luminance 0.60 is scaled down to 0.60, keeping its hue;
--   * Neon on a map part becomes Glass (gems, shards and effects keep Neon);
--   * Reflectance is capped at 0.05;
--   * PointLight / SpotLight / SurfaceLight Brightness is capped at 1.6 and Range at 40.
-- Gems, shards, effects, gem girls, gem cards and characters are left alone.

local MoodLight = {}

MoodLight.MAX_LUMA = 0.60
MoodLight.MAX_BRIGHTNESS = 1.6
MoodLight.MAX_RANGE = 40
MoodLight.MAX_REFLECTANCE = 0.05
MoodLight.ATTRIBUTE = "HG_MoodLight"
MoodLight.OFF_ATTRIBUTE = "HG_MoodOff"

-- name fragments that stay bright: gems, shards and effects (lower case)
MoodLight.ALLOW = {
	"gem", "crystal", "shard", "core", "crest", "crack glow", "brazier fire", "candle flame", "flame",
	"washline", "foamband", "splashring", "rift", "blade", "spill", "portal beam", "portal face",
	"rush beam", "rush glow", "mist", "smoke", "sparkle", "trail", "flash", "glow", "streak",
	"ember", "spark", "beam", "portalglow",
}

-- name fragments that are never touched: gem girls, gem cards, characters
MoodLight.SKIP = {
	"DeepWellGirls", "GirlCards", "HG_CastRigs",
}

local function luma(c: Color3): number
	return 0.2126 * c.R + 0.7152 * c.G + 0.0722 * c.B
end

function MoodLight.tone(c: Color3): Color3
	local l = luma(c)
	if l <= MoodLight.MAX_LUMA or l <= 0 then
		return c
	end
	local k = MoodLight.MAX_LUMA / l
	return Color3.new(c.R * k, c.G * k, c.B * k)
end

local function allowed(name: string): boolean
	local n = string.lower(name)
	for _, word in ipairs(MoodLight.ALLOW) do
		if string.find(n, word, 1, true) then
			return true
		end
	end
	return false
end

local function skipped(inst: Instance): boolean
	local node: Instance? = inst
	while node and node ~= workspace do
		for _, word in ipairs(MoodLight.SKIP) do
			if node.Name == word then
				return true
			end
		end
		if node:IsA("Model") and node:FindFirstChildOfClass("Humanoid") then
			return true
		end
		node = node.Parent
	end
	return false
end

function MoodLight.start()
	if workspace:GetAttribute(MoodLight.ATTRIBUTE) then
		return
	end
	if workspace:GetAttribute(MoodLight.OFF_ATTRIBUTE) then
		print("[MoodLight] off: HG_MoodOff is set")
		return
	end
	local parts, neon, shiny, lights = 0, 0, 0, 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") then
			if not skipped(d) and not allowed(d.Name) then
				local c = d.Color
				if luma(c) > MoodLight.MAX_LUMA then
					d.Color = MoodLight.tone(c)
					parts += 1
				end
				if d.Material == Enum.Material.Neon then
					d.Material = Enum.Material.Glass
					neon += 1
				end
				if d.Reflectance > MoodLight.MAX_REFLECTANCE then
					d.Reflectance = MoodLight.MAX_REFLECTANCE
					shiny += 1
				end
			end
		elseif d:IsA("Light") then
			local changed = false
			if d.Brightness > MoodLight.MAX_BRIGHTNESS then
				d.Brightness = MoodLight.MAX_BRIGHTNESS
				changed = true
			end
			if d.Range > MoodLight.MAX_RANGE then
				d.Range = MoodLight.MAX_RANGE
				changed = true
			end
			if changed then
				lights += 1
			end
		end
	end
	workspace:SetAttribute(MoodLight.ATTRIBUTE, true)
	workspace:SetAttribute("HG_MoodParts", parts)
	workspace:SetAttribute("HG_MoodNeon", neon)
	workspace:SetAttribute("HG_MoodShiny", shiny)
	workspace:SetAttribute("HG_MoodLights", lights)
	print(string.format("[MoodLight] toned %d parts, %d neon, %d shiny, %d lights; caps luma %.2f, brightness %.1f, range %d",
		parts, neon, shiny, lights, MoodLight.MAX_LUMA, MoodLight.MAX_BRIGHTNESS, MoodLight.MAX_RANGE))
end

return MoodLight
