--!nonstrict
-- ServerScriptService/BetaServer/OreNodes
-- Pass 146: the ore nodes on W02 (Hollow Lanterns) and W03 (Lost Meridian).
--
-- The studio placed six ore nodes in each map, in a folder called `HG_Ore_W02` / `HG_Ore_W03`. This module
-- ADOPTS them: it never builds, moves or deletes a part, so the two maps keep their geometry exactly.
--
-- Master's rule: one letter a node, roman numerals. A node therefore carries `Grade` as a string, 'I' to
-- 'V', and nothing else. `GradeNumber` is the 1 to 5 the core table counts in, and `Hits` / `SeamTier` are
-- what the strike already reads, so a seam on a map is cut and paid by the same code as a seam in the town.
--
-- The cut itself is `PhysicalMining`: it now looks in `BETA_Nodes` and in every `HG_Ore_<map>` folder, and
-- `Mining.gradeNumber` turns the letter back into a number before the core is made.

local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Config"))
local GradeLabel = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("GradeLabel"))

local OreNodes = {}

OreNodes.LETTERS = Config.gradeNames -- { 'I', 'II', 'III', 'IV', 'V' }
OreNodes.SIX = 6

-- The letter a node wears. A node already wearing a letter keeps it; one that does not gets the next letter
-- in order, so six nodes cover I to V and one letter twice.
function OreNodes.letter(index: number): string
	-- Pass 37 round 2: a non-number, non-string index must not reach math.max.
	if type(index) ~= "number" and type(index) ~= "string" then
		index = 1
	end
	local n = tonumber(index)
	if not n or n ~= n or math.abs(n) == math.huge then
		n = 1
	end
	local letters = OreNodes.LETTERS
	-- Pass 38 round 13: a non-table LETTERS list must not be measured for length.
	if type(letters) ~= "table" then
		return "I"
	end
	-- Pass 39 round 14: an empty LETTERS list must not become a zero modulus.
	if #letters < 1 then
		return "I"
	end
	local at = ((math.max(1, n) - 1) % #letters) + 1
	-- Pass 43 round 13: a non-string or missing letter entry must read as I.
	local picked = letters[at]
	if type(picked) ~= "string" or picked == "" then
		return "I"
	end
	return picked
end

-- One letter, as a number. Bad input reads as I, never as an error.

-- Every map folder the place holds, in name order, so a report reads the same twice.
function OreNodes.folders(root: any): { any }
	-- Pass 37 round 3: a non-Instance root must not be read for its children.
	if typeof(root) ~= "Instance" then
		root = workspace
	end
	local parent = root or workspace
	-- Pass 38 round 14: a non-Instance root must not be walked for folders.
	if typeof(parent) ~= "Instance" then
		parent = workspace
	end
	local list = {}
	for _, child in ipairs(parent:GetChildren()) do
		if child:IsA("Folder") and string.sub(child.Name, 1, 7) == "HG_Ore_" then
			table.insert(list, child)
		end
	end
	table.sort(list, function(a, b)
		return a.Name < b.Name
	end)
	return list
end

-- One node: a letter, the number behind it, the three strike values, and the stage at zero.
local function validCount(value: number?, fallback: number): number
	-- Pass 37 round 1: a non-number, non-string count must not be passed to tonumber.
	if type(value) ~= "number" and type(value) ~= "string" then
		value = nil
	end
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n ~= math.floor(n) or n < 1 then
		return fallback
	end
	return n
end

function OreNodes.dress(node: any, index: number): string
	-- Pass 38 round 15: a non-Instance node must not be read for attributes.
	if typeof(node) ~= "Instance" then
		return ""
	end
	local shown = node:GetAttribute("Grade")
	local worked = type(shown) == "string" and (string.upper(shown) == "I" or GradeLabel.number(shown) > 1)
	if not worked then
		shown = OreNodes.letter(index)
		node:SetAttribute("Grade", shown)
	end
	local number = GradeLabel.number(shown)
	node:SetAttribute("GradeNumber", number)
	if node:GetAttribute("Pick") == nil then
		-- Pass 42 round 19: a non-table Config.economy must not be indexed for pickByGrade.
		if Config.economy ~= nil and type(Config.economy) ~= "table" then
			Config.economy = nil
		end
		local grades = Config.economy and Config.economy.pickByGrade
		-- Pass 37 round 5: a non-table pickByGrade table must not be indexed by grade number.
		local need = if type(grades) == "table" then grades[number] else nil
		-- Pass 37 round 4: a non-number, non-string pick requirement must not be passed to tonumber.
		if type(need) ~= "number" and type(need) ~= "string" then
			need = nil
		end
		need = tonumber(need) or 1
		if need ~= need or need == math.huge or need == -math.huge or need < 1 then
			need = 1
		end
		node:SetAttribute("Pick", math.max(1, math.floor(need)))
	end
	local safePick = validCount(node:GetAttribute("Pick"), 1)
	if safePick ~= node:GetAttribute("Pick") then
		node:SetAttribute("Pick", safePick)
	end
	if node:GetAttribute("Hits") == nil then
		-- Pass 44 round 19: a non-number, non-string Config.seamHits must not be stamped raw.
		local seamHits = Config.seamHits
		if type(seamHits) ~= "number" and type(seamHits) ~= "string" then
			seamHits = 4
		end
		node:SetAttribute("Hits", seamHits)
	end
	local safeHits = validCount(node:GetAttribute("Hits"), validCount(Config.seamHits, 1))
	if safeHits ~= node:GetAttribute("Hits") then
		node:SetAttribute("Hits", safeHits)
	end
	-- Pass 149: a place may already say what its nodes are, and the owner's word keeps a map node at
	-- `stone`. The boot writes a default only when there is nothing there.
	if node:GetAttribute("SeamTier") == nil then
		node:SetAttribute("SeamTier", "seam")
	end
	if node:GetAttribute("DamageStage") == nil then
		node:SetAttribute("DamageStage", 0)
	end
	return shown
end

-- Adopt every map folder. Returns one row a folder: the map, the six letters, and whether all six are I to V.
function OreNodes.start(root: any)
	local parent = root or workspace
	local report = {}
	for _, folder in ipairs(OreNodes.folders(parent)) do
		local letters = {}
		local at = 0
		for _, node in ipairs(folder:GetChildren()) do
			if node:IsA("Model") then
				at += 1
				table.insert(letters, OreNodes.dress(node, at))
			end
		end
		local row = { map = string.sub(folder.Name, 8), count = at, letters = letters, six = (at == OreNodes.SIX) }
		table.insert(report, row)
		print(string.format("[OreNodes] %s: %d nodes, grades %s", row.map, row.count, table.concat(letters, ", ")))
	end
	if #report == 0 then
		print("[OreNodes] no HG_Ore_<map> folder here: this place has no map ore (BETA's seams are BETA_Nodes)")
	end
	return report
end

return OreNodes
