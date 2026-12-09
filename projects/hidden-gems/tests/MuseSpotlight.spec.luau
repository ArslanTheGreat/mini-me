--!strict
-- The spotlight must be stable for a whole UTC day and rotate through every Muse.

local MuseSpotlight = require("../src/shared/MuseSpotlight")

local ids = { "mica", "sable", "cinder", "halcyon" }
assert(MuseSpotlight.for_day(0, ids) == "mica")
assert(MuseSpotlight.for_day(3, ids) == "halcyon")
assert(MuseSpotlight.for_day(4, ids) == "mica")
assert(MuseSpotlight.for_day(1, ids) == "sable")
assert(MuseSpotlight.for_day(1, ids) ~= MuseSpotlight.for_day(0, ids))
assert(MuseSpotlight.day_number(86400 * 3 + 500) == 3)
assert(MuseSpotlight.day_number(0) == 0)

local ok = pcall(function()
	MuseSpotlight.for_day(0, {})
end)
assert(not ok, "an empty Muse list must fail")

print("MuseSpotlight.spec ok")
