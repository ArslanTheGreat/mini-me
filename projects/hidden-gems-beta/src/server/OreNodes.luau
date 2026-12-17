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

local function validCount(value, fallback)
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n < 1 then
		return fallback
	end
	return math.floor(n)
end

-- The letter a node wears. A node already wearing a letter keeps it; one that does not gets the next letter
-- in order, so six nodes cover I to V and one letter twice.
function OreNodes.letter(index: number): string
	local letters = OreNodes.LETTERS
	local at = ((math.max(1, index) - 1) % #letters) + 1
	return letters[at]
end

-- One letter, as a number. Bad input reads as I, never as an error.

-- Every map folder the place holds, in name order, so a report reads the same twice.
function OreNodes.folders(root: any): { any }
	local parent = root or workspace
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
function OreNodes.dress(node: any, index: number): string
	local shown = node:GetAttribute("Grade")
	if type(shown) == "string" then
		shown = string.upper(shown)
	end
	local worked = type(shown) == "string" and (shown == "I" or GradeLabel.number(shown) > 1)
	if not worked then
		shown = OreNodes.letter(index)
	end
	if node:GetAttribute("Grade") ~= shown then
		node:SetAttribute("Grade", shown)
	end
	local number = GradeLabel.number(shown)
	node:SetAttribute("GradeNumber", number)
	if node:GetAttribute("Pick") == nil then
		local rows = Config.economy and Config.economy.pickByGrade
		local need = type(rows) == "table" and tonumber(rows[number]) or 1
		if not need or need ~= need or need == math.huge or need == -math.huge then
			need = 1
		end
		node:SetAttribute("Pick", math.max(1, math.floor(need)))
	end
	-- Pass 20 round 12: a pre-set Pick or Hits must still be a finite positive count.
	local pick = node:GetAttribute("Pick")
	local safePick = validCount(pick, 1)
	if safePick ~= pick then
		node:SetAttribute("Pick", safePick)
	end
	if node:GetAttribute("Hits") == nil then
		node:SetAttribute("Hits", Config.seamHits)
	end
	local hits = node:GetAttribute("Hits")
	local safeHits = validCount(hits, validCount(Config.seamHits, 1))
	if safeHits ~= hits then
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
		local nodes = {}
		for _, node in ipairs(folder:GetChildren()) do
			if node:IsA("Model") then
				table.insert(nodes, node)
			end
		end
		table.sort(nodes, function(a, b)
			return a.Name < b.Name
		end)
		for _, node in ipairs(nodes) do
			at += 1
			table.insert(letters, OreNodes.dress(node, at))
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
