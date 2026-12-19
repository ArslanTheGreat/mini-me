--!nonstrict
-- ServerScriptService/BetaServer/TreeDepth
-- Pass 158, the owner's word: one look, one owner.
--
-- `RusticForms` builds every tree in the town, in the gnarled look the owner sees. This module stands
-- down for trees and may not build one. Two builders choosing a look by boot order is not a look, it
-- is a coin toss: whichever pass ran last won, and no one could say why a tree looked as it did.
--
-- What this module still does: it removes the forest it built in passes 102 to 156, so one builder owns
-- every tree, and it keeps the `TreeControl` bindable so a probe can ask. `Rebuild` answers false and
-- `Count` answers 0. The old crowns it hid stay hidden, because the hidden look is the look the town
-- wants; `RusticForms` hides them around its own spots at boot.
--
-- Where a tree stands is not decided here or anywhere else: `src/shared/TreeSpots.luau` holds the 39
-- spots, and every spot names the one builder that plants it. A tree position in this file would be a
-- second truth.

local TreeDepth = {}

function TreeDepth.run()
	local t0 = os.clock()
	local removed = 0
	local old = workspace:FindFirstChild("HG_TreeDepth")
	if old then
		for _, t in ipairs(old:GetChildren()) do
			if t:IsA("Folder") then
				removed += 1
			end
		end
		old:Destroy()
	end
	print(string.format(
		"[Trees] stands down for trees: RusticForms owns all of them. %d old trees removed, no spot read, %.2f s",
		removed, os.clock() - t0))
	return 0
end

function TreeDepth.start()
	local ok, removed = pcall(TreeDepth.run)
	if not ok then
		print("[Trees] stand-down failed: " .. tostring(removed))
	end
	local control = game:GetService("ServerStorage"):FindFirstChild("TreeControl")
	if control and not control:IsA("BindableFunction") then
		control:Destroy()
		control = nil
	end
	if not control then
		control = Instance.new("BindableFunction")
		control.Name = "TreeControl"
		control.Parent = game:GetService("ServerStorage")
	end
	control.OnInvoke = function(action)
		if type(action) ~= "string" then
			return nil
		end
		if action == "Rebuild" or action == "Count" then
			-- one look, one owner: this module has nothing to rebuild and nothing to count
			return 0
		end
		return nil
	end
end

return TreeDepth
