--!nonstrict
-- scripts/rig/guard.luau
-- One rule, written once: a rig or a probe never touches a player who is really playing.
--
-- The pickaxe rig used to take Players:GetPlayers()[1] - the first real player in the server, which is the
-- owner - put a Tool in his Backpack, moved seams around his root and swung as him. He could not move and
-- jittered, because our code kept writing his root. This module is the guard that stops that.
--
-- The rig is sent to Studio as raw text, so it carries the same function inline; this file is the reference
-- copy and the one the Python test reads. Keep the two strings identical.

local Guard = {}

Guard.BETA_PLACE = 102583151469622

function Guard.placeId(): number
	local ok, id = pcall(function()
		return game.PlaceId
	end)
	return if ok and type(id) == "number" then id else 0
end

function Guard.players(): { string }
	local Players = game:GetService("Players")
	local names = {}
	for _, p in ipairs(Players:GetPlayers()) do
		table.insert(names, p.Name)
	end
	return names
end

-- Returns true when a player is present. It prints exactly one line. Pass 112: Play always has one local
-- player, so a rig cannot wait for an empty server; the rule is that it never touches one. Callers run on the
-- dummy and skip the tests that would need a LocalPlayer.
function Guard.refuse(tag: string): (boolean, string)
	local names = Guard.players()
	if #names == 0 then
		return false, ""
	end
	local line = string.format(
		"[%s] NOT TOUCHING: %d player(s) in the server (%s); the rig works on RigDummy only",
		tag, #names, table.concat(names, ", "))
	print(line)
	return true, line
end

return Guard
