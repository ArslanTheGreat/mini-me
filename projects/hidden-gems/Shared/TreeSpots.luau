--!nonstrict
-- ServerScriptService/BetaServer and ReplicatedStorage/Shared: TreeSpots
-- One marker per tree, in `workspace.HG_TreeSpots`. A spot is not a part of a tree: a crown can be
-- removed, hidden or rebuilt, and the spot stays. Both builders plant only from these spots, and each
-- takes only the spots its `HG_TreeOwner` names.
--
-- The 39 rows are read off BETA v394 and listed with their drop in docs/TREE-CANOPY-FAULT.md. The
-- crown removal in v403 took the 112 crowns that used to carry these spots, so this list is now the
-- only record of where the trees stand. Keep it here, in the repo, so a wiped place is rebuilt.

local TreeSpots = {}

TreeSpots.FOLDER = "HG_TreeSpots"
TreeSpots.SIZE = 1.5

-- id, x, z, ground y (the marker stands on it), the base drop the tree fix makes, and the owner.
TreeSpots.LIST = {
	{ id = "T01", x = 4741.1, z = 808.3, y = 12.0, drop = 37.2, owner = "RusticForms" }, -- 741 studs from the spawn, 3 of 3 crowns in the plan
	{ id = "T02", x = 4197.2, z = 923.6, y = 8.3, drop = 36.6, owner = "RusticForms" }, -- 227 studs from the spawn, 0 of 4 crowns in the plan
	{ id = "T03", x = 4655.1, z = 883.5, y = 12.1, drop = 36.0, owner = "RusticForms" }, -- 659 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T04", x = 4593.2, z = 947.4, y = 12.1, drop = 36.0, owner = "RusticForms" }, -- 608 studs from the spawn, 3 of 4 crowns in the plan
	{ id = "T05", x = 4455.8, z = 1024.3, y = 12.1, drop = 36.0, owner = "RusticForms" }, -- 503 studs from the spawn, 4 of 5 crowns in the plan
	{ id = "T06", x = 4324.0, z = 887.3, y = 0.1, drop = 36.0, owner = "RusticForms" }, -- 333 studs from the spawn, 3 of 4 crowns in the plan
	{ id = "T07", x = 4039.8, z = 1116.6, y = 12.0, drop = 36.0, owner = "RusticForms" }, -- 307 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T08", x = 3961.7, z = 1116.6, y = 12.0, drop = 36.0, owner = "RusticForms" }, -- 307 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T09", x = 3938.8, z = 883.2, y = 0.1, drop = 36.0, owner = "RusticForms" }, -- 94 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T10", x = 3910.8, z = 857.2, y = 0.1, drop = 36.0, owner = "RusticForms" }, -- 100 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T11", x = 3724.0, z = 1109.3, y = 43.0, drop = 36.0, owner = "RusticForms" }, -- 406 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T12", x = 3408.3, z = 947.4, y = 12.1, drop = 36.0, owner = "RusticForms" }, -- 607 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T13", x = 3361.0, z = 947.7, y = 43.0, drop = 36.0, owner = "RusticForms" }, -- 653 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T14", x = 3804.3, z = 923.6, y = 8.3, drop = 31.6, owner = "RusticForms" }, -- 225 studs from the spawn, 0 of 4 crowns in the plan
	{ id = "T15", x = 4248.8, z = 439.2, y = -120.0, drop = 31.0, owner = "RusticForms" }, -- 448 studs from the spawn, 3 of 4 crowns in the plan
	{ id = "T16", x = 4194.9, z = 1100.3, y = 12.0, drop = 31.0, owner = "RusticForms" }, -- 348 studs from the spawn, 2 of 4 crowns in the plan
	{ id = "T17", x = 4090.8, z = 857.2, y = 0.1, drop = 31.0, owner = "RusticForms" }, -- 101 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T18", x = 4072.8, z = 789.2, y = 0.0, drop = 31.0, owner = "RusticForms" }, -- 76 studs from the spawn, 3 of 4 crowns in the plan
	{ id = "T19", x = 4018.8, z = 344.2, y = -120.0, drop = 31.0, owner = "RusticForms" }, -- 468 studs from the spawn, 3 of 4 crowns in the plan
	{ id = "T20", x = 3920.9, z = 1140.5, y = 43.0, drop = 31.0, owner = "RusticForms" }, -- 338 studs from the spawn, 3 of 4 crowns in the plan
	{ id = "T21", x = 3806.6, z = 1100.3, y = 12.0, drop = 31.0, owner = "RusticForms" }, -- 347 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T22", x = 3677.5, z = 887.3, y = 0.1, drop = 31.0, owner = "RusticForms" }, -- 331 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T23", x = 3557.1, z = 833.6, y = 0.1, drop = 31.0, owner = "RusticForms" }, -- 443 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T24", x = 3535.4, z = 1044.3, y = 43.0, drop = 31.0, owner = "RusticForms" }, -- 519 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T25", x = 3400.0, z = 754.5, y = 12.0, drop = 31.0, owner = "RusticForms" }, -- 603 studs from the spawn, 3 of 4 crowns in the plan
	{ id = "T26", x = 3252.7, z = 830.1, y = 12.0, drop = 31.0, owner = "RusticForms" }, -- 748 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T27", x = 4747.9, z = 830.4, y = 12.0, drop = 26.0, owner = "RusticForms" }, -- 748 studs from the spawn, 2 of 4 crowns in the plan
	{ id = "T28", x = 4705.2, z = 845.4, y = 12.1, drop = 26.0, owner = "RusticForms" }, -- 706 studs from the spawn, 4 of 5 crowns in the plan
	{ id = "T29", x = 4640.5, z = 947.7, y = 43.0, drop = 26.0, owner = "RusticForms" }, -- 655 studs from the spawn, 3 of 4 crowns in the plan
	{ id = "T30", x = 4469.0, z = 1046.1, y = 43.0, drop = 26.0, owner = "RusticForms" }, -- 524 studs from the spawn, 3 of 3 crowns in the plan
	{ id = "T31", x = 4444.4, z = 833.6, y = 0.0, drop = 26.0, owner = "RusticForms" }, -- 445 studs from the spawn, 2 of 4 crowns in the plan
	{ id = "T32", x = 4346.2, z = 1062.5, y = 12.0, drop = 26.0, owner = "RusticForms" }, -- 427 studs from the spawn, 3 of 4 crowns in the plan
	{ id = "T33", x = 4277.5, z = 1109.3, y = 43.0, drop = 26.0, owner = "RusticForms" }, -- 407 studs from the spawn, 3 of 4 crowns in the plan
	{ id = "T34", x = 4062.8, z = 883.2, y = 0.1, drop = 26.0, owner = "RusticForms" }, -- 95 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T35", x = 3970.8, z = 379.2, y = -120.0, drop = 26.0, owner = "RusticForms" }, -- 434 studs from the spawn, 0 of 4 crowns in the plan
	{ id = "T36", x = 3928.8, z = 789.2, y = 0.1, drop = 26.0, owner = "RusticForms" }, -- 75 studs from the spawn, 1 of 4 crowns in the plan
	{ id = "T37", x = 3655.3, z = 1062.5, y = 12.0, drop = 26.0, owner = "RusticForms" }, -- 426 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T38", x = 3546.0, z = 1020.6, y = 12.1, drop = 26.0, owner = "RusticForms" }, -- 500 studs from the spawn, 4 of 4 crowns in the plan
	{ id = "T39", x = 3446.1, z = 999.8, y = 43.0, drop = 26.0, owner = "RusticForms" }, -- 585 studs from the spawn, 4 of 4 crowns in the plan
}

local function folder()
	local f = workspace:FindFirstChild(TreeSpots.FOLDER)
	if not f then
		f = Instance.new("Folder")
		f.Name = TreeSpots.FOLDER
		f.Parent = workspace
	end
	return f
end

-- Make a marker for every row that has none, and leave an existing one alone. Returns how many it made.
function TreeSpots.seed()
	local f = folder()
	local made = 0
	for _, row in ipairs(TreeSpots.LIST) do
		local name = "TreeSpot_" .. row.id
		if not f:FindFirstChild(name) then
			local p = Instance.new("Part")
			p.Name = name
			p.Size = Vector3.new(TreeSpots.SIZE, TreeSpots.SIZE, TreeSpots.SIZE)
			p.CFrame = CFrame.new(row.x, row.y, row.z)
			p.Anchored = true
			p.CanCollide = false
			p.CanQuery = false
			p.CanTouch = false
			p.Transparency = 1
			p:SetAttribute("HG_TreeSpot", true)
			p:SetAttribute("HG_TreeOwner", row.owner)
			p:SetAttribute("HG_TreeDrop", row.drop)
			p.Parent = f
			made += 1
		end
	end
	return made
end

-- The spots one builder owns, in a fixed order so two runs plant the same trees.
function TreeSpots.spotsFor(owner: string)
	if type(owner) ~= "string" then
		return {}
	end
	local out = {}
	for _, p in ipairs(folder():GetChildren()) do
		if p:IsA("BasePart") and p:GetAttribute("HG_TreeSpot") and p:GetAttribute("HG_TreeOwner") == owner then
			table.insert(out, p)
		end
	end
	table.sort(out, function(a, b)
		return a.Name < b.Name
	end)
	return out
end

return TreeSpots
