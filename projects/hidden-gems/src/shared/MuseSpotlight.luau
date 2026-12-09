--!strict
-- Daily Muse spotlight. Pure and deterministic: the same UTC day gives the same Muse
-- on every client, so the HUD and the gallery agree without a server round trip.
-- The caller passes the ordered Muse ids; this module owns only the day-to-id rule.

local MuseSpotlight = {}

function MuseSpotlight.for_day(day: number, ids: { string }): string
	assert(#ids > 0, "spotlight needs at least one Muse")
	local index = (math.floor(day) % #ids) + 1
	return ids[index]
end

function MuseSpotlight.day_number(now: number): number
	return math.floor(now / 86400)
end

return MuseSpotlight
