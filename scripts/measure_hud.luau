--!nocheck
-- scripts/measure_hud.luau
-- Measures the real HUD layout at three screen sizes, using the same ReplicatedStorage/Shared/HudLayout
-- module the game uses. Not a test dummy: the module is the code that positions the bar, the banner,
-- the hint, the cards and the seam tags, so these are the numbers the game will produce.
--
--   ../../.tools/luau scripts/measure_hud.luau           (from the repo root)
--   ../../.tools/luau scripts/measure_hud.luau --json    (machine-readable, for the test gate)
--
-- For each size it prints the button side in px, the number of overlapping pairs found by a rectangle
-- intersection test over every visible element, and the empty share of the middle band.

local HudLayout = require("../projects/hidden-gems-beta/src/shared/HudLayout")

local SIZES = {
	{ name = "small phone", w = 320, h = 568 },
	{ name = "phone", w = 390, h = 844 },
	{ name = "tablet", w = 768, h = 1024 },
}

-- where the seam tags would land for a player standing in the pit, in viewport px
local TAG_SPOTS = {
	{ 110, 210 }, { 300, 180 }, { 190, 420 }, { 40, 300 }, { 250, 300 },
}

local function measure(size)
	local vp = HudLayout.viewport(size.w, size.h)
	local bar = HudLayout.bottomBar(vp)
	local top = HudLayout.topBar(vp)
	local banner = HudLayout.banner(vp)
	local hint = HudLayout.hint(vp)
	local cards = HudLayout.edgeCards(vp, 3)
	local resources = HudLayout.plan(vp).resources
	local guide = HudLayout.guidePanel(vp)
	local guideButton = { x = guide.x, y = guide.y + guide.h + 8, w = 150, h = 32 }

	local rects = { top, banner, hint, resources, guide, guideButton }
	local named = { { "TopBar", top }, { "Banner", banner }, { "Hint", hint },
		{ "Resources", resources }, { "GuideHud", guide }, { "GuideButton", guideButton } }
	for i, r in ipairs(bar.buttons) do
		table.insert(rects, r)
		table.insert(named, { "Button " .. (HudLayout.BUTTONS[i] or tostring(i)), r })
	end
	for i, r in ipairs(cards) do
		table.insert(rects, r)
		table.insert(named, { "Card " .. i, r })
	end
	local tagsShown = 0
	for i, spot in ipairs(TAG_SPOTS) do
		local reserved = { top, banner, hint, resources, guide, guideButton }
		for _, card in ipairs(cards) do
			table.insert(reserved, card)
		end
		local r = HudLayout.clampTag(vp, spot[1], spot[2], 14, 14, reserved)
		if r then
			table.insert(rects, r)
			table.insert(named, { "Tag " .. i, r })
			tagsShown += 1
		end
	end

	local overlaps = HudLayout.overlaps(rects)
	local labels = {}
	for _, pair in ipairs(overlaps) do
		table.insert(labels, string.format("%s / %s", named[pair[1]][1], named[pair[2]][1]))
	end

	local minSide = math.huge
	for _, r in ipairs(bar.buttons) do
		minSide = math.min(minSide, math.min(r.w, r.h))
	end

	local chrome = { top, banner, hint }
	for _, r in ipairs(bar.buttons) do
		table.insert(chrome, r)
	end
	for _, r in ipairs(cards) do
		table.insert(chrome, r)
	end
	local band = HudLayout.middleBand(vp, chrome)
	local centre = HudLayout.centreClear(vp, rects)
	local cardGap = #cards >= 2 and (cards[2].y - (cards[1].y + cards[1].h)) or nil
	local cardMargin = #cards >= 1 and (vp.w - (cards[1].x + cards[1].w)) or nil

	return {
		name = size.name,
		width = size.w,
		height = size.h,
		shortEdge = vp.short,
		buttonPx = math.floor(bar.side * 10 + 0.5) / 10,
		minTouchPx = minSide,
		gapPx = bar.gap,
		overlaps = #overlaps,
		overlapLabels = labels,
		middleEmpty = math.floor(band.emptyShare * 1000 + 0.5) / 1000,
		centreClear = math.floor(centre * 1000 + 0.5) / 1000,
		middleIntruders = band.intruders,
		cards = #cards,
		cardGap = cardGap,
		cardMargin = cardMargin,
		tags = tagsShown,
		rects = rects,
	}
end

local wantJson = false
for _, arg in ipairs({ ... }) do
	if arg == "--json" then
		wantJson = true
	end
end

local results = {}
for _, size in ipairs(SIZES) do
	table.insert(results, measure(size))
end

if wantJson then
	print("{")
	print('  "sizes": [')
	for i, r in ipairs(results) do
		print(string.format(
			'    {"name": "%s", "width": %d, "height": %d, "buttonPx": %.1f, "minTouchPx": %.1f, "overlaps": %d, "middleEmpty": %.3f, "centreClear": %.3f, "cards": %d, "cardGap": %s, "cardMargin": %s, "tags": %d}%s',
			r.name, r.width, r.height, r.buttonPx, r.minTouchPx, r.overlaps, r.middleEmpty, r.centreClear, r.cards,
			r.cardGap and string.format("%.0f", r.cardGap) or "null",
			r.cardMargin and string.format("%.0f", r.cardMargin) or "null",
			r.tags, i < #results and "," or ""))
	end
	print("  ]")
	print("}")
else
	print(string.format("%-12s %-11s %-9s %-9s %-9s %-8s %s", "size", "viewport", "button", "touch min",
		"overlaps", "middle", "cards"))
	print(string.rep("-", 74))
	for _, r in ipairs(results) do
		print(string.format("%-12s %-11s %-9.1f %-9.1f %-9d %-8.3f %d", r.name,
			string.format("%dx%d", r.width, r.height), r.buttonPx, r.minTouchPx, r.overlaps,
			r.middleEmpty, r.cards))
		if #r.overlapLabels > 0 then
			for _, label in ipairs(r.overlapLabels) do
				print("   overlap: " .. label)
			end
		end
	end
	print(string.rep("-", 74))
	print("button = side of one bottom-bar button in px; touch min = smallest visible button side;")
	print("overlaps = rectangle-intersection pairs over every visible element;")
	print("middle = empty share of the middle band as a fraction of screen width.")
end
