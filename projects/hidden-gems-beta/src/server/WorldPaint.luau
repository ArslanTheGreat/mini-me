--!nonstrict
-- ServerScriptService/BetaServer/WorldPaint
-- Pass 58: nothing on the map stays unpainted. Four batches, each with its own count.
--
-- The rules this module keeps:
--  * colour and material only: no position, no size, no parent, no delete
--  * the Abyss, the pit backdrop and the Gloaming Reach are painted dark, never lightened
--  * nature keeps its own family: moss and timber greens, warm stone, muted water
--  * Neon parts are left alone: they are the lights and the seam glow, and the game reads them
--  * no new geometry. The seam report prints 0 unless a gap has to be closed.

local Paint = {}

local P = {
	timberDark = Color3.fromRGB(96, 70, 48),
	timberMid = Color3.fromRGB(126, 94, 64),
	plaster = Color3.fromRGB(184, 172, 150),
	stoneGrey = Color3.fromRGB(132, 130, 124),
	stoneWarm = Color3.fromRGB(158, 140, 116),
	rust = Color3.fromRGB(124, 84, 58),
	brass = Color3.fromRGB(186, 146, 84),
	copper = Color3.fromRGB(160, 104, 66),
	moss = Color3.fromRGB(96, 124, 78),
	mossDeep = Color3.fromRGB(78, 104, 64),
	mossPale = Color3.fromRGB(110, 132, 86),
	flame = Color3.fromRGB(224, 174, 108),
	glass = Color3.fromRGB(200, 182, 144),
	shadow = Color3.fromRGB(38, 34, 40),
	shadowSoft = Color3.fromRGB(58, 52, 58),
	water = Color3.fromRGB(86, 110, 104),
}
Paint.PALETTE = P

local M = Enum.Material

-- batch 1: the big groups that were never painted
local BATCH1 = {
	"HG_HangingGardens", "HG_Abyss", "HG_CliffFoundations", "HG_SpringveilFalls",
	"HG_Gloaming_Reach", "HG_Giant_Trees", "HG_AbyssVeil", "HG_SwitchbackMistGarden",
	"HG_RimGeology", "HG_TreeSpots", "HG_RouteRepairs", "F_SunlitLedge", "Z_PitBackdrop",
}
-- batch 2: what the look pass left behind inside the town group
local BATCH2 = {
	"HG_Wellmouth_Workings", "HG_Verdant_Pass", "HG_SunlitQuarter",
	"HG_WellmouthWalkways", "HG_Town_Dressing",
}
-- batch 3: everything outside the town group
local BATCH3 = {
	"Foliage", "VillageCavern", "BETA_Nodes", "Cabins", "ConstructionZone", "Tools",
	"ClaimPlots", "Billboards", "Props", "DeepWellGirls", "DeepWellPortal",
}

local DARK = {
	HG_Abyss = true, Z_PitBackdrop = true, HG_Gloaming_Reach = true,
}
local NATURE = {
	Foliage = true, HG_Giant_Trees = true, HG_TreeSpots = true, HG_HangingGardens = true,
	HG_RimGeology = true, HG_AbyssVeil = true, HG_SpringveilFalls = true,
	HG_SwitchbackMistGarden = true, F_SunlitLedge = true,
}

local stats = { painted = 0, matched = 0, neon = 0, batches = {}, added = 0, root = nil }
-- ------------------------------------------------------------------ helpers
local function hashOf(p)
	if typeof(p) ~= "Vector3" then
		return 0
	end
	return math.floor(math.abs(p.X) * 0.37 + math.abs(p.Z) * 0.61 + math.abs(p.Y) * 1.3) % 10
end

local function luma(c)
	if typeof(c) ~= "Color3" then
		return 0
	end
	return 0.2126 * c.R + 0.7152 * c.G + 0.0722 * c.B
end

-- Built work: the same family as the look pass, so the new paint matches the town.
local function classifyBuilt(p)
	if typeof(p) ~= "Instance" or not p:IsA("BasePart") then
		return P.stoneGrey, M.Slate
	end
	local n = string.lower(p.Name)
	local size = p.Size
	local flat = size.Y <= 1.6 and (size.X * size.Z) >= 40
	local tall = size.Y >= size.X * 1.4 and size.Y >= size.Z * 1.4

	if string.find(n, "window") or string.find(n, "pane") or string.find(n, "glass") then
		return Color3.fromRGB(112, 142, 132), M.Glass
	end
	if flat or string.find(n, "floor") or string.find(n, "street") or string.find(n, "ground")
		or string.find(n, "plaza") or string.find(n, "path") or string.find(n, "ledge")
		or string.find(n, "bedrock") or string.find(n, "tread") or string.find(n, "ramp")
		or string.find(n, "kerb") or string.find(n, "step") or string.find(n, "walkway") then
		local c = p.Color
		return (c.R > c.B + 0.04) and P.stoneWarm or P.stoneGrey, M.Slate
	end
	if string.find(n, "awning") or string.find(n, "cloth") or string.find(n, "banner")
		or string.find(n, "flag") or string.find(n, "sack") or string.find(n, "rope") or string.find(n, "net") then
		return P.stoneWarm, M.Fabric
	end
	if (string.find(n, "bolt") or string.find(n, "strap") or string.find(n, "hinge") or string.find(n, "iron")
		or string.find(n, "chain") or string.find(n, "grate") or string.find(n, "hoist") or string.find(n, "band")
		or string.find(n, "bracket") or string.find(n, "axle")) and size.Y > 0.6 then
		return P.rust, M.CorrodedMetal
	end
	if string.find(n, "lantern") or string.find(n, "lamp") then
		return P.flame, M.Glass
	end
	if string.find(n, "bell") or string.find(n, "brass") or string.find(n, "handle")
		or string.find(n, "knob") or string.find(n, "candle") or string.find(n, "key") then
		return P.brass, M.Metal
	end
	if string.find(n, "moss") or string.find(n, "vine") or string.find(n, "herb") or string.find(n, "leaf") then
		return P.moss, M.LeafyGrass
	end
	if string.find(n, "promenade") or string.find(n, "pad") or string.find(n, "cap") then
		return P.stoneGrey, M.Slate
	end
	if string.find(n, "panel") or string.find(n, "picket") or string.find(n, "paling")
		or string.find(n, "hoarding") or string.find(n, "sign") or string.find(n, "board") then
		return P.timberMid, M.WoodPlanks
	end
	if string.find(n, "roof") or string.find(n, "shingle") or string.find(n, "tile") or string.find(n, "gutter") then
		if (p.Position.X + p.Position.Z) % 3 < 1.4 then
			return P.rust, M.CorrodedMetal
		end
		return P.timberDark, M.WoodPlanks
	end
	if string.find(n, "plank") or string.find(n, "beam") or string.find(n, "post") or string.find(n, "rafter")
		or string.find(n, "deck") or string.find(n, "ladder") or string.find(n, "fence") or string.find(n, "shutter")
		or string.find(n, "barrel") or string.find(n, "crate") or string.find(n, "cart") or string.find(n, "timber")
		or string.find(n, "rail") or tall then
		return P.timberDark, M.WoodPlanks
	end
	-- the street band reads built, not wooden: one part in three is stone or pale mortar
	if p.Position.Z > 856 and p.Position.Z < 946 and p.Position.Y > -4 and p.Position.Y < 40 then
		local s = hashOf(p.Position) % 3
		if s == 0 then
			local tone = hashOf(p.Position) % 6
			if tone < 3 then
				return P.stoneGrey, M.Slate
			elseif tone < 5 then
				return P.plaster, M.Concrete
			end
			return P.stoneWarm, M.Slate
		end
	end
	local h = hashOf(p.Position)
	if h < 3 then
		return P.plaster, M.Concrete
	elseif h < 5 then
		return P.stoneGrey, M.Slate
	elseif h < 7 then
		return P.stoneWarm, M.Slate
	elseif h < 9 then
		return P.timberMid, M.WoodPlanks
	end
	return P.timberDark, M.WoodPlanks
end

-- Nature: moss, timber greens, warm stone, muted water. Never a pale sheet.
local function classifyNature(p)
	if typeof(p) ~= "Instance" or not p:IsA("BasePart") then
		return P.moss, M.LeafyGrass
	end
	local n = string.lower(p.Name)
	if string.find(n, "water") or string.find(n, "fall") or string.find(n, "stream")
		or string.find(n, "pool") or string.find(n, "spray") or string.find(n, "mist") then
		return P.water, M.Glass
	end
	if string.find(n, "leaf") or string.find(n, "leaves") or string.find(n, "tree") or string.find(n, "foliage")
		or string.find(n, "bush") or string.find(n, "canopy") or string.find(n, "pine") or string.find(n, "fern")
		or string.find(n, "grass") or string.find(n, "shrub") or string.find(n, "vine") or string.find(n, "moss")
		or string.find(n, "garden") or string.find(n, "planter") or string.find(n, "hedge") then
		local h = hashOf(p.Position)
		local c = (h < 4) and P.moss or ((h < 7) and P.mossDeep or P.mossPale)
		return c, M.LeafyGrass
	end
	if string.find(n, "rock") or string.find(n, "cliff") or string.find(n, "stone") or string.find(n, "boulder")
		or string.find(n, "strata") or string.find(n, "ledge") or string.find(n, "spire") or string.find(n, "face") then
		local c = p.Color
		return (c.R > c.B + 0.04) and P.stoneWarm or P.stoneGrey, M.Slate
	end
	if string.find(n, "trunk") or string.find(n, "branch") or string.find(n, "root") or string.find(n, "bark")
		or string.find(n, "log") or string.find(n, "stump") then
		return P.timberDark, M.WoodPlanks
	end
	local h = hashOf(p.Position)
	if h < 4 then
		return P.mossDeep, M.LeafyGrass
	elseif h < 7 then
		return P.stoneWarm, M.Slate
	elseif h < 9 then
		return P.moss, M.LeafyGrass
	end
	return P.timberMid, M.WoodPlanks
end

-- The dark three: keep the gloom. Nothing here goes above a third of full brightness.
local function classifyDark(p)
	if typeof(p) ~= "Instance" or not p:IsA("BasePart") then
		return P.shadow, M.Slate
	end
	local n = string.lower(p.Name)
	if string.find(n, "water") or string.find(n, "pool") then
		return Color3.fromRGB(46, 62, 62), M.Glass
	end
	local h = hashOf(p.Position)
	local c
	if h < 4 then
		c = P.shadow
	elseif h < 6 then
		c = P.shadowSoft
	elseif h < 8 then
		c = Color3.fromRGB(52, 44, 40)
	else
		c = Color3.fromRGB(66, 54, 46)
	end
	if luma(c) > 0.34 then
		c = P.shadow
	end
	local m = (h % 3 == 0) and M.Slate or M.CorrodedMetal
	if string.find(n, "rock") or string.find(n, "cliff") or string.find(n, "stone") then
		m = M.Slate
	end
	return c, m
end

local function classify(p, mode)
	if typeof(p) ~= "Instance" or not p:IsA("BasePart") then
		return P.stoneGrey, M.Slate
	end
	if mode == "dark" then
		return classifyDark(p)
	elseif mode == "nature" then
		return classifyNature(p)
	end
	return classifyBuilt(p)
end

-- A part is plain when it is not in the palette, or pale, or flat plastic.
local PALETTE_LIST = {
	P.timberDark, P.timberMid, P.plaster, P.stoneGrey, P.stoneWarm, P.rust, P.brass,
	P.copper, P.moss, P.mossDeep, P.mossPale, P.flame, P.glass, P.shadow, P.shadowSoft,
	P.water, Color3.fromRGB(112, 142, 132),
}
local function inCharacter(d)
	if typeof(d) ~= "Instance" then
		return false
	end
	local model = d:FindFirstAncestorOfClass("Model")
	while model do
		if model:FindFirstChildOfClass("Humanoid") then
			return true
		end
		model = model.Parent and model.Parent:FindFirstAncestorOfClass("Model") or nil
	end
	return false
end

local function modeOfAncestors(d)
	if typeof(d) ~= "Instance" then
		return "built"
	end
	local a = d
	while a do
		if a.Name and DARK[a.Name] then
			return "dark"
		end
		if a.Name and NATURE[a.Name] then
			return "nature"
		end
		a = a.Parent
	end
	return "built"
end

local function isPlain(d)
	if typeof(d) ~= "Instance" or not d:IsA("BasePart") or d:IsA("Terrain") then
		return false
	end
	if d.Material == M.Neon then
		return false
	end
	local c = d.Color
	for _, q in ipairs(PALETTE_LIST) do
		if math.abs(c.R - q.R) < 0.055 and math.abs(c.G - q.G) < 0.055 and math.abs(c.B - q.B) < 0.055 then
			return false
		end
	end
	return true
end

local function modeFor(name)
	if type(name) ~= "string" then
		return "built"
	end
	if DARK[name] then
		return "dark"
	elseif NATURE[name] then
		return "nature"
	end
	return "built"
end

local function paintGroup(group, mode, tag)
	if typeof(group) ~= "Instance" then
		return 0, 0, 0, {}
	end
	local painted, matched, neon = 0, 0, 0
	local plainNames = {}
	for _, d in ipairs(group:GetDescendants()) do
		if d:IsA("BasePart") then
			if d.Material == M.Neon then
				neon += 1
			else
				local colour, material = classify(d, mode)
				-- guard: no pale sheet, and the dark three stay dark
				if mode == "dark" and luma(colour) > 0.34 then
					colour = P.shadow
				end
				if math.min(colour.R, math.min(colour.G, colour.B)) > 0.72 then
					colour, material = P.stoneWarm, M.Slate
				end
				if d.Color ~= colour or d.Material ~= material then
					d.Color = colour
					d.Material = material
					painted += 1
				else
					matched += 1
				end
				if not tag and #plainNames < 6 and isPlain(d) then
					table.insert(plainNames, d.Name)
				end
			end
		end
	end
	return painted, matched, neon, plainNames
end

local function runBatch(index, names)
	if type(names) ~= "table" then
		return 0
	end
	local painted, matched, neon, found, missing = 0, 0, 0, 0, {}
	for _, name in ipairs(names) do
		local group = workspace:FindFirstChild(name, true)
		if group then
			local p, m, n = paintGroup(group, modeFor(name))
			painted += p
			matched += m
			neon += n
			found += 1
		else
			table.insert(missing, name)
		end
	end
	stats.painted += painted
	stats.matched += matched
	stats.neon += neon
	stats.batches[index] = { painted = painted, matched = matched, groups = found, neon = neon }
	local line = string.format("[Paint] batch %d: %d parts painted, %d already in the palette, %d groups, %d Neon parts left as lights",
		index, painted, matched, found, neon)
	if #missing > 0 then
		line = line .. " | not found: " .. table.concat(missing, ", ")
	end
	print(line)
	return painted
end

-- ------------------------------------------------------------------ batch 4: audit
function Paint.audit()
	local plain = {}
	local total, plainCount, chars = 0, 0, 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") then
			total += 1
			if inCharacter(d) then
				chars += 1
			elseif isPlain(d) then
				plainCount += 1
				if #plain < 25 then
					table.insert(plain, string.format("%s (in %s) %s/%s", d.Name, d.Parent and d.Parent.Name or "?", tostring(d.Color), tostring(d.Material)))
				end
			end
		end
	end
	print(string.format("[Paint] batch 4 audit: %d parts in the world, %d dressed characters skipped, %d still plain",
		total, chars, plainCount))
	for _, line in ipairs(plain) do
		print("[Paint] plain: " .. line)
	end
	return plainCount
end

-- Batch 4, first half: paint whatever is still plain, by its own family.
function Paint.sweep()
	local painted = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and d.Material ~= M.Neon and isPlain(d) and not inCharacter(d) then
			local colour, material = classify(d, modeOfAncestors(d))
			if modeOfAncestors(d) == "dark" and luma(colour) > 0.34 then
				colour = P.shadow
			end
			if math.min(colour.R, math.min(colour.G, colour.B)) > 0.72 then
				colour, material = P.stoneWarm, M.Slate
			end
			d.Color = colour
			d.Material = material
			painted += 1
		end
	end
	print(string.format("[Paint] batch 4 sweep: %d parts painted that no batch had reached", painted))
	return painted
end

local started = false

function Paint.start()
	if started then
		return
	end
	if workspace:GetAttribute("HG_PaintOff") == true then
		print("[Paint] HG_PaintOff is set: nothing painted")
		return
	end
	stats.painted, stats.matched, stats.neon, stats.added = 0, 0, 0, 0
	print("[Paint] pass 58: four batches")
	runBatch(1, BATCH1)
	runBatch(2, BATCH2)
	runBatch(3, BATCH3)
	print(string.format("[Paint] seam pieces added: %d", stats.added))
	stats.painted += Paint.sweep()
	local plain = Paint.audit()
	print(string.format("[Paint] total painted %d, matched %d, Neon kept %d, plain left %d",
		stats.painted, stats.matched, stats.neon, plain))
	started = true
end

return Paint
