--!strict
-- MoodLight: the map sits in a dim, hazy look; only gems, shards and effects stay bright.
-- Master, 17 Dec 2026: "less bright stuff ... the whites really be bright lights ... the gems cant be
-- bright thats cool but not areas and shit".
--
-- Runs once at boot, after the look pass. It never writes the Lighting service and never moves or
-- deletes a part. It only tones what is already in the workspace:
--   * a map part above luminance 0.60 is scaled down to 0.60, keeping its hue (small epsilon so an
--     already-dim part is never rewritten);
--   * Neon on a map part becomes Glass (gems, shards and effects keep Neon);
--   * Reflectance is capped at 0.05;
--   * PointLight / SpotLight / SurfaceLight Brightness is capped at 1.6 and Range at 40, safely
--     under pcall, with NaN sent to 0 and infinity to the cap;
--   * gems, shards, effects, gem girls, gem cards and characters are left alone, except that a
--     speech board or held lantern on a character is a prop and still gets toned.
--
-- Pass 2: the allowlist matches whole words and phrases (camel case split), a second start() is a
-- no-op but refresh() can re-scan after a respawn or a rebuilt map, and one broken instance never
-- stops the pass (it is counted in HG_MoodErrors).

local MoodLight = {}

MoodLight.MAX_LUMA = 0.60
MoodLight.MAX_BRIGHTNESS = 1.6
MoodLight.MAX_RANGE = 40
MoodLight.MAX_REFLECTANCE = 0.05
MoodLight.LUMA_EPSILON = 0.0005
MoodLight.ATTRIBUTE = "HG_MoodLight"
MoodLight.OFF_ATTRIBUTE = "HG_MoodOff"

-- words and phrases that stay bright: gems, shards and effects (lower case)
MoodLight.ALLOW = {
	"gem", "crystal", "shard", "core", "crest", "crack glow", "brazier fire", "candle flame", "flame",
	"washline", "foamband", "splashring", "rift", "blade", "spill", "portal beam", "portal face",
	"rush beam", "rush glow", "mist", "smoke", "sparkle", "trail", "flash", "glow", "streak",
	"ember", "spark", "beam", "portalglow",
}

-- parts under a skipped character that are prop boards or held lanterns, not skin or clothes
MoodLight.ALWAYS = {
	"BubbleBoard", "Lantern",
}

-- name fragments that are never touched: gem girls, gem cards, characters
MoodLight.SKIP = {
	"DeepWellGirls", "GirlCards", "HG_CastRigs",
}

local function luma(c: Color3): number
	return 0.2126 * c.R + 0.7152 * c.G + 0.0722 * c.B
end

-- Splits camelCase (RushCore, PortalGlow) and keeps runs of 1 to 3 joined words, so a part
-- called Wash Line still matches the allowlist entry "washline" while Scoreboard never matches
-- "core".
function MoodLight.words(name: string): { string }
	local text = if type(name) == "string" then name else ""
	text = string.gsub(text, "(%l)(%u)", "%1 %2")
	text = string.gsub(text, "(%u)(%u%l)", "%1 %2")
	local out = {}
	for word in string.gmatch(string.lower(text), "[%a%d]+") do
		out[#out + 1] = word
	end
	return out
end

local function matches(words: { string }, phrase: string): boolean
	local p = MoodLight.words(phrase)
	if #p == 0 or #words == 0 then
		return false
	end
	if #p == 1 then
		for i = 1, #words do
			local joined = ""
			for j = i, math.min(#words, i + 2) do
				joined ..= words[j]
				if joined == p[1] then
					return true
				end
			end
		end
		return false
	end
	for i = 1, #words - #p + 1 do
		local same = true
		for j = 1, #p do
			if words[i + j - 1] ~= p[j] then
				same = false
				break
			end
		end
		if same then
			return true
		end
	end
	return false
end

function MoodLight.allowed(name: string): boolean
	local words = MoodLight.words(name)
	for _, phrase in ipairs(MoodLight.ALLOW) do
		if matches(words, phrase) then
			return true
		end
	end
	return false
end

function MoodLight.always(name: string): boolean
	local words = MoodLight.words(name)
	for _, phrase in ipairs(MoodLight.ALWAYS) do
		if matches(words, phrase) then
			return true
		end
	end
	return false
end

function MoodLight.tone(c: Color3): Color3
	if typeof(c) ~= "Color3" then
		return c
	end
	if c.R ~= c.R or c.G ~= c.G or c.B ~= c.B or math.abs(c.R) == math.huge or math.abs(c.G) == math.huge or math.abs(c.B) == math.huge then
		return Color3.new(0, 0, 0)
	end
	local l = luma(c)
	if l <= MoodLight.MAX_LUMA + MoodLight.LUMA_EPSILON or l <= 0 then
		return c
	end
	local k = MoodLight.MAX_LUMA / l
	return Color3.new(c.R * k, c.G * k, c.B * k)
end

-- Caps one light's Brightness and Range. Reads and writes sit in pcall so a Light-like instance
-- without those properties is skipped safely; NaN goes to 0 and infinity lands on the cap.
function MoodLight.capLight(light: any): boolean
	local changed = false
	local okB, b = pcall(function() return light.Brightness end)
	if okB and typeof(b) == "number" then
		if b ~= b or b == -math.huge or b < 0 then
			if pcall(function() light.Brightness = 0 end) then changed = true end
		elseif b > MoodLight.MAX_BRIGHTNESS then
			if pcall(function() light.Brightness = MoodLight.MAX_BRIGHTNESS end) then changed = true end
		end
	end
	local okR, r = pcall(function() return light.Range end)
	if okR and typeof(r) == "number" then
		if r ~= r or r == -math.huge or r < 0 then
			if pcall(function() light.Range = 0 end) then changed = true end
		elseif r > MoodLight.MAX_RANGE then
			if pcall(function() light.Range = MoodLight.MAX_RANGE end) then changed = true end
		end
	end
	return changed
end

local function skipped(inst: Instance): boolean
	if typeof(inst) ~= "Instance" then
		return true
	end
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

function MoodLight.scan()
	local parts, neon, shiny, lights, errors = 0, 0, 0, 0, 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if typeof(d) ~= "Instance" then
			continue
		end
		local ok = pcall(function()
			if d:IsA("BasePart") then
				local skip = skipped(d)
				if (not skip or MoodLight.always(d.Name)) and not MoodLight.allowed(d.Name) then
					local c = d.Color
					if luma(c) > MoodLight.MAX_LUMA + MoodLight.LUMA_EPSILON then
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
				if MoodLight.capLight(d) then
					lights += 1
				end
			end
		end)
		if not ok then
			errors += 1
		end
	end
	workspace:SetAttribute("HG_MoodParts", parts)
	workspace:SetAttribute("HG_MoodNeon", neon)
	workspace:SetAttribute("HG_MoodShiny", shiny)
	workspace:SetAttribute("HG_MoodLights", lights)
	workspace:SetAttribute("HG_MoodErrors", errors)
	print(string.format("[MoodLight] toned %d parts, %d neon, %d shiny, %d lights, %d errors; caps luma %.2f, brightness %.1f, range %d",
		parts, neon, shiny, lights, errors, MoodLight.MAX_LUMA, MoodLight.MAX_BRIGHTNESS, MoodLight.MAX_RANGE))
	return { parts = parts, neon = neon, shiny = shiny, lights = lights, errors = errors }
end

function MoodLight.start()
	if workspace:GetAttribute(MoodLight.ATTRIBUTE) then
		return
	end
	if workspace:GetAttribute(MoodLight.OFF_ATTRIBUTE) == true then
		print("[MoodLight] off: HG_MoodOff is set")
		return
	end
	local counts = MoodLight.scan()
	workspace:SetAttribute(MoodLight.ATTRIBUTE, true)
	return counts
end

-- A second pass for a respawn or a rebuilt map: safe to call any time. Parts already under the
-- cap, gems and effects are left alone, so only new bright parts are counted.
function MoodLight.refresh()
	if workspace:GetAttribute(MoodLight.OFF_ATTRIBUTE) == true then
		print("[MoodLight] refresh off: HG_MoodOff is set")
		return { parts = 0, neon = 0, shiny = 0, lights = 0, errors = 0 }
	end
	return MoodLight.scan()
end

return MoodLight
