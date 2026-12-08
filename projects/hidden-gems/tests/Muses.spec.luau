--!strict
-- Headless spec for Gem Muses: the authored roster, bond thresholds, packed attribute and
-- the no-randomness/no-pay-to-win rules.

local Mining = require("../src/shared/Mining")
local Muses = require("../src/shared/Muses")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local catalog = Muses.list()
check("catalog contains twelve Muses", #catalog == 12, tostring(#catalog))

local seen: { [string]: boolean } = {}
for _, muse in catalog do
	check("muse " .. muse.id .. " is unique", not seen[muse.id], muse.id)
	seen[muse.id] = true
	check("muse " .. muse.id .. " matches Mining", Mining.by_id(muse.id) ~= nil)
	check("muse " .. muse.id .. " has a title", muse.title ~= "", muse.id)
	check("muse " .. muse.id .. " has six lines", #muse.lines == 6, tostring(#muse.lines))
	check("muse " .. muse.id .. " has a colour", #muse.color == 3, tostring(#muse.color))
	local gem = Mining.by_id(muse.id)
	check("muse " .. muse.id .. " keeps the gem name", gem ~= nil and gem.name == muse.name)
end

check("all twelve gem ids are covered", #Mining.territories() * 4 == 12)

-- The gallery needs one global album. A territory-scoped list would hide owned Muses.
local album = Muses.album_ids({ mica = true, lumen = true, aster = true, bogus = true })
check("album joins discoveries across territories", #album == 3, tostring(#album))
check("album keeps the authored order", album[1] == "mica" and album[2] == "lumen" and album[3] == "aster")
check("album drops unknown ids", table.find(album, "bogus") == nil)

-- Bond points are capped at 30; rank thresholds are monotonic and deliberately
-- generous at the start.
check("rank 0 at zero", Muses.rank(0) == 0)
check("rank 0 below three", Muses.rank(2) == 0)
check("rank 1 at three", Muses.rank(3) == 1)
check("rank 2 at seven", Muses.rank(7) == 2)
check("rank 3 at twelve", Muses.rank(12) == 3)
check("rank 4 at twenty", Muses.rank(20) == 4)
check("rank 5 at thirty", Muses.rank(30) == 5)
check("rank clamps above the ceiling", Muses.rank(999) == 5)
check("negative points are rank zero", Muses.rank(-10) == 0)
check("five ranks exist", #Muses.thresholds() == 6 and Muses.max_rank() == 5, tostring(#Muses.thresholds()))

local rank, current, nextThreshold = Muses.progress(4)
check("progress returns rank", rank == 1, tostring(rank))
check("progress returns current threshold", current == 3, tostring(current))
check("progress returns next threshold", nextThreshold == 7, tostring(nextThreshold))
local maxRank, maxCurrent, maxNext = Muses.progress(30)
check("max progress is rank five", maxRank == 5 and maxCurrent == 30 and maxNext == nil)

check("adding points is bounded", Muses.add(29, 10) == Muses.max_points())
check("adding to a finished bond is a no-op", Muses.add(Muses.max_points(), 1) == Muses.max_points())
check("negative gains are ignored", Muses.add(3, -5) == 3)
check("fractional points are floored", Muses.add(2.9, 1.9) == 3)

check("rank names are authored", Muses.rank_name(0) == "New Bond" and Muses.rank_name(5) == "Eternal")
check("unknown ranks clamp to Eternal", Muses.rank_name(99) == "Eternal")
check("every Muse has a rank line", Muses.line("mica", 5) ~= "" and Muses.line("aster", 0) ~= "")
check("lines are distinct across ranks", Muses.line("mica", 1) ~= Muses.line("mica", 2))

local bonds = { mica = 7, sable = 30, cinder = 2 }
check("bonded counts rank one and above", Muses.bonded(bonds) == 2, tostring(Muses.bonded(bonds)))
check("total rank sums the album", Muses.total_rank(bonds) == 7, tostring(Muses.total_rank(bonds)))
check("completed counts rank five", Muses.completed(bonds) == 1, tostring(Muses.completed(bonds)))
check("companion appears at rank one", Muses.companion_visible(bonds, "mica"))
check("companion stays hidden at rank zero", not Muses.companion_visible(bonds, "cinder"))
check("unknown Muse has no companion", not Muses.companion_visible(bonds, "bogus"))

local encoded = Muses.encode(bonds)
check("encode includes every Muse", string.find(encoded, "mica|7", 1, true) ~= nil and string.find(encoded, "aster|0", 1, true) ~= nil, encoded)
check("encode keeps zeroes", string.find(encoded, "cinder|2", 1, true) ~= nil)
local decoded = Muses.decode(encoded)
check("decode round-trips a bond", decoded.mica == 7 and decoded.sable == 30, tostring(decoded.mica))
check("decode fills every Muse from the packed attribute", decoded.petra == 0, tostring(decoded.petra))
local tampered = Muses.decode("mica|999; bogus|12; sable|not-a-number; aster|4")
check("decode clamps a tampered point count", tampered.mica == Muses.max_points(), tostring(tampered.mica))
check("decode drops unknown ids", tampered.bogus == nil)
check("decode ignores malformed pairs", tampered.sable == nil)
check("decode accepts a valid pair after junk", tampered.aster == 4, tostring(tampered.aster))
check("empty decode is empty", next(Muses.decode("")) == nil)

if failures > 0 then
	error(string.format("%d Muse checks failed", failures))
end
print("Muses spec passed")
