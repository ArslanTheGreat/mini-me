-- Set the letter grade on the 103 word-grade nodes of W02 and W03.
-- Plan: plans/w02-w03-grades.md. Run in Edit, one map per run. Nothing is moved or renamed.
local MAP = "W02" -- change to "W03" for the second map

local NODES = {
-- W02 Hollow Lanterns, 39 nodes
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_01", letter = "II", number = 2 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_02", letter = "II", number = 2 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_03", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_04", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_05", letter = "II", number = 2 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_06", letter = "II", number = 2 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_07", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_08", letter = "II", number = 2 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_09", letter = "II", number = 2 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Gem_10", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_01", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_02", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_03", letter = "II", number = 2 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_04", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_05", letter = "II", number = 2 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_06", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_07", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_08", letter = "II", number = 2 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_09", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_10", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_11", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_12", letter = "II", number = 2 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_13", letter = "I", number = 1 },
	{ map = "W02", path = "ServerStorage.HG_Ore_Nodes.HG_Ore_Shard_14", letter = "I", number = 1 },
	{ map = "W02", path = "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_01", letter = "I", number = 1 },
	{ map = "W02", path = "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_02", letter = "II", number = 2 },
	{ map = "W02", path = "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_03", letter = "I", number = 1 },
	{ map = "W02", path = "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_04", letter = "II", number = 2 },
	{ map = "W02", path = "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_05", letter = "I", number = 1 },
	{ map = "W02", path = "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_06", letter = "I", number = 1 },
	{ map = "W02", path = "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_07", letter = "II", number = 2 },
	{ map = "W02", path = "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_08", letter = "I", number = 1 },
	{ map = "W02", path = "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_09", letter = "II", number = 2 },
	{ map = "W02", path = "Workspace.HG_DeepHall_C.HG_Ore_Deep.HG_Ore_Deep_10", letter = "I", number = 1 },
	{ map = "W02", path = "Workspace.HG_Mushroom_Ore.HG_Mushroom_01", letter = "III", number = 3 },
	{ map = "W02", path = "Workspace.HG_Mushroom_Ore.HG_Mushroom_02", letter = "IV", number = 4 },
	{ map = "W02", path = "Workspace.HG_Mushroom_Ore.HG_Mushroom_03", letter = "IV", number = 4 },
	{ map = "W02", path = "Workspace.HG_Mushroom_Ore.HG_Mushroom_04", letter = "V", number = 5 },
	{ map = "W02", path = "Workspace.HG_Mushroom_Ore.HG_Mushroom_05", letter = "III", number = 3 },
-- W03 Lost Meridian, 64 nodes
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Deep_01", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Deep_02", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Deep_03", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Deep_04", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Deep_05", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Deep_06", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Deep_07", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Deep_08", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Deep_09", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Deep_10", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_01", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_02", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_03", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_04", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_05", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_06", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_07", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_08", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_09", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_10", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_11", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_12", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_13", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_15", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_16", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_17", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_18", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_19", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_21", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_22", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Field_24", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Gem_01", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Gem_02", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Gem_03", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Gem_04", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Gem_05", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Gem_06", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Gem_07", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Gem_08", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_01", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_02", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_03", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_04", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_05", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_06", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_07", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_08", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_09", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_10", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_11", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_12", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_13", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_14", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_15", letter = "II", number = 2 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_16", letter = "I", number = 1 },
	{ map = "W03", path = "ServerStorage.HG_OreNodes.HG_Ore_Shard_17", letter = "I", number = 1 },
	{ map = "W03", path = "Workspace.HG_Geodes.HG_Geode_01", letter = "III", number = 3 },
	{ map = "W03", path = "Workspace.HG_Geodes.HG_Geode_02", letter = "III", number = 3 },
	{ map = "W03", path = "Workspace.HG_Geodes.HG_Geode_03", letter = "III", number = 3 },
	{ map = "W03", path = "Workspace.HG_Geodes.HG_Geode_04", letter = "IV", number = 4 },
	{ map = "W03", path = "Workspace.HG_Geodes.HG_Geode_05", letter = "IV", number = 4 },
	{ map = "W03", path = "Workspace.HG_Geodes.HG_Geode_06", letter = "III", number = 3 },
	{ map = "W03", path = "Workspace.HG_Geodes.HG_Geode_07", letter = "IV", number = 4 },
	{ map = "W03", path = "Workspace.HG_Geodes.HG_Geode_08", letter = "III", number = 3 },
}

local set, miss, left, missed = 0, 0, 0, {}
local letters = { I = true, II = true, III = true, IV = true, V = true }
for _, row in ipairs(NODES) do
	if row.map == MAP then
		local node = game
		for part in string.gmatch(row.path, "[^%.]+") do
			node = node and node:FindFirstChild(part)
		end
		if node then
			node:SetAttribute("Grade", row.letter)
			node:SetAttribute("GradeNumber", row.number)
			local trigger = node:FindFirstChild("Trigger")
			if trigger and trigger:GetAttribute("Grade") ~= nil then
				trigger:SetAttribute("Grade", row.letter)
			end
			set += 1
			if not letters[node:GetAttribute("Grade")] then left += 1 end
		else
			miss += 1
			if #missed < 8 then table.insert(missed, row.path) end
		end
	end
end
return string.format("%s set %d miss %d letter-left %d %s", MAP, set, miss, left, table.concat(missed, " "))
