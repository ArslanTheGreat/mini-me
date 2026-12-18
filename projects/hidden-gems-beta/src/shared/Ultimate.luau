--!nonstrict
-- ReplicatedStorage/Shared/Ultimate
-- Pass 148: the ultimate contract. EVERY girl's card feeds this one module: charge, the moment it fires,
-- what it does to seams and ore, the cooldown, and what the HUD shows while it charges.
--
-- Charge is earned in play and never sold. There is no shop row and no coin for it: the
-- only paths in are the two the card code already pays: `cut` (a seam cut) and `fight` (a creature driven off
-- or a fight won). Both arrive as a rise in the girl's bond; the size of the rise says which one it was.
-- Every number lives in the tables below, so a balance pass changes data, not code.
--
-- Colour means race: the six families are the six colours of `Roster.familyColour`. A family that has no
-- wiring yet says so (`wired = false`) and the bar stays empty rather than pretending.
--
-- No Roblox API is used, so `scripts/test/test_ultimate.py` runs this exact file headless.

local Ultimate = {}

-- ---------------------------------------------------------------- the numbers
Ultimate.CHARGE = {
	cut = 12, -- one seam cut
	fight = 8, -- one creature run off or one fight won
	cap = 100, -- the cap: a full charge is this
}
Ultimate.COOLDOWN = 45 -- seconds from firing to the next charge starting to count again
Ultimate.CINEMATIC = 3.5 -- seconds, exact
Ultimate.SHOW = {
	width = 296, -- px, the UI contract's panel width at 320
	height = 44, -- px, the contract's touch floor
	text = 12, -- px, the contract's smallest text
	label = "FINAL", -- what the bar says while it charges
	readyLabel = "READY", -- what it says at full
}
Ultimate.REDEEM = {
	swing = 3, -- Ember: this many seams are left one swing from breaking
	grade = 1, -- Tide: the core pays this many letters higher
	reveal = 20, -- Umbra: seams stay shown for this many seconds
	radius = 18, -- studs, the reach of a family that touches seams
	revealRadius = 30, -- studs, the reach of Nightglass
}

-- ---------------------------------------------------------------- the families
-- kind: swing (seams left one swing short), grade (the core pays higher), reveal (seams shown through rock).
-- A family with wired = false is in the contract and says "not wired yet"; nothing fires.
Ultimate.FAMILIES = {
	Ember = {
		wired = true,
		name = "Cinder Break",
		kind = "swing",
		seams = 3,
		radius = Ultimate.REDEEM.radius,
		line = "Three seams are left one swing from breaking.",
	},
	Tide = {
		wired = true,
		name = "Salt Sweep",
		kind = "grade",
		seams = 1,
		radius = Ultimate.REDEEM.radius,
		line = "The nearest core pays one letter higher.",
	},
	Umbra = {
		wired = true,
		name = "Nightglass",
		kind = "reveal",
		seams = 1,
		radius = Ultimate.REDEEM.revealRadius,
		line = "The dark gives up its seams for twenty seconds.",
	},
	Verdant = {
		wired = true,
		name = "Root Answer",
		kind = "roots",
		seams = 0,
		radius = 18,
		targets = 3,
		hold = 3.0,
		damage = 15,
		ticks = 3,
		slow = 0.4,
		slowSeconds = 2.0,
		duration = 5.0,
		line = "Roots hold three creatures, then slow them.",
	},
	Gale = {
		wired = true,
		name = "Long Wind",
		kind = "wind",
		seams = 0,
		radius = 0,
		duration = 6.0,
		seconds = 6.0,
		jumps = 1,
		jump = 1,
		line = "Six seconds of full sprint wind and one extra air jump.",
	},
	Radiant = {
		wired = true,
		name = "Dawn Hold",
		kind = "dawn",
		seams = 0,
		radius = 0,
		duration = 8.0,
		seconds = 8.0,
		grade = 1,
		catches = 1,
		catch = 1,
		line = "Eight seconds of warm ring: next core pays one grade higher, next fall is caught.",
	},
}

-- ---------------------------------------------------------------- the rules
function Ultimate.gain(source: string): number
	return Ultimate.CHARGE[source] or 0
end

-- One award of charge, capped. A number that is not a number adds nothing.
function Ultimate.add(charge: number, source: string): number
	local cap = Ultimate.CHARGE.cap
	local base = if type(charge) == "number" and charge == charge then charge else 0
	local nextValue = base + Ultimate.gain(source)
	if nextValue > cap then
		nextValue = cap
	end
	if nextValue < 0 then
		nextValue = 0
	end
	return nextValue
end

-- The bar's share, 0 to 1, for the HUD.
function Ultimate.share(charge: number): number
	local cap = Ultimate.CHARGE.cap
	if type(charge) ~= "number" or charge ~= charge then
		return 0
	end
	return math.clamp(charge / cap, 0, 1)
end

-- Can it fire now? Returns ok, reason. `readyAt` is the clock reading the cooldown ends at.
function Ultimate.canFire(charge: number, now: number, readyAt: number, family: string): (boolean, string)
	local row = Ultimate.FAMILIES[family]
	if not row then
		return false, "no such family"
	end
	if row.wired ~= true then
		return false, "not wired yet"
	end
	if type(charge) ~= "number" or charge ~= charge or charge == math.huge or charge == -math.huge or charge < Ultimate.CHARGE.cap then
		return false, "still charging"
	end
	if type(readyAt) == "number" and (readyAt ~= readyAt or readyAt == math.huge or readyAt == -math.huge) then
		return false, "cooling down"
	end
	if type(now) ~= "number" or now ~= now or now == math.huge or now == -math.huge then
		return false, "cooling down"
	end
	if type(readyAt) == "number" and now < readyAt then
		return false, string.format("cooling down for %d s", math.ceil(readyAt - now))
	end
	return true, "ready"
end

-- The one line the HUD shows. Never longer than 40 letters.
function Ultimate.label(charge: number, now: number, readyAt: number, family: string): string
	local row = Ultimate.FAMILIES[family]
	if not row then
		return "NO FINAL"
	end
	-- An unwired family still has a real bar, so it shows the real number and never a words-only
	-- notice: a string like "FINAL NOT WIRED" sat under the health bar in every frame the owner saw.
	if row.wired ~= true then
		return string.format("%s %d%%", Ultimate.SHOW.label, math.floor(Ultimate.share(charge) * 100))
	end
	local ok, reason = Ultimate.canFire(charge, now, readyAt, family)
	if ok then
		return string.upper(row.name)
	end
	if reason == "still charging" then
		return string.format("%s %d%%", Ultimate.SHOW.label, math.floor(Ultimate.share(charge) * 100))
	end
	return string.upper(reason)
end

-- How many girls are wired today, and how many are left. The count is read by the systems board.
Ultimate.WIRED_FAMILIES = 6
Ultimate.TOTAL_FAMILIES = 6

return Ultimate
