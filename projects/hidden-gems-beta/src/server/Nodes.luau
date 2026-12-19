--!nonstrict
-- ServerScriptService/BetaServer/Nodes
-- ADOPTS the place's node folder. It never builds and it never destroys.
--
-- Why: `VillageCavern` fills `workspace.BETA_Nodes` with the mine's tier seams (52 of them, each with
-- `SeamTier` and `Hits`), and `MiningService` wires the prompts on whatever children the folder holds.
-- The old version of this file destroyed the folder and rebuilt 12 Sunlit Ledge nodes, which would
-- wipe the mine's seams on the first server start. See `docs/MODULE-CONTRACT.md`.
--
--   Nodes.build(root?) -> (children, count)
--     folder exists  : the folder's own children, unchanged, and how many there are
--     folder missing : an empty list and 0, with a warning; nothing is created
--
-- `root` is for the headless spec, which has no `workspace`. In the game it is left out and the
-- function reads `workspace`; the `or` only reads it when no root was passed.

local Nodes = {}

function Nodes.build(root: any)
	if root ~= nil and typeof(root) ~= "Instance" then
		return {}, 0
	end
	local parent = root or workspace
	local holder = parent:FindFirstChild("BETA_Nodes")
	if not holder then
		local line = "[Nodes] no workspace.BETA_Nodes: nothing to adopt, 0 nodes (this module never builds)"
		if warn then
			warn(line)
		else
			print(line)
		end
		return {}, 0
	end
	local children = holder:GetChildren()
	return children, #children
end

return Nodes
