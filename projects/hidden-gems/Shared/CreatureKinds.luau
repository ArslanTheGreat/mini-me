--!nonstrict
-- ReplicatedStorage/Shared/CreatureKinds
-- Pass 8 round 6: one alias table for CreatureLife, CreatureShells and CreatureIdle.
-- The kind names are the four owner kinds plus the bat and the BETA lion; every model name,
-- prefixed name and Kind attribute in any of the three modules resolves through this table.

local CreatureKinds = {}

-- RockBeetle is the BETA model name for GeodeGrub, not a second kind.
CreatureKinds.ALIASES = {
	bat = "CaveBat", cavebat = "CaveBat",
	moth = "LanternMoth", glowmoth = "LanternMoth", lanternmoth = "LanternMoth",
	beetle = "GeodeGrub", rockbeetle = "GeodeGrub", grub = "GeodeGrub", geodegrub = "GeodeGrub",
	crab = "CaveCrab", cavecrab = "CaveCrab", crystalcrab = "CaveCrab",
	skitter = "SandSkitter", sandskitter = "SandSkitter",
	mundanelion = "Mundane_Lion",
}

function CreatureKinds.slug(text): string
	return string.gsub(string.lower(tostring(text)), "[%s_%-]", "")
end

return CreatureKinds
