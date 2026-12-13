--!strict
-- ReplicatedStorage/Shared/HudLayout
-- Every HUD position on Hidden Gems comes from here, so a phone and a tablet lay out from the same
-- numbers. The rules this file enforces, from Master and Pyro's agreements:
--   * ONE row in the bottom bar, laid out by shares of the SHORT edge of the screen, never by a fixed
--     pixel offset. That is what stops SHOP landing on tool 3 and SET on the end of the bar.
--   * every button at least 44 px on its short side (the accessibility floor), and a UITextSizeConstraint
--     belongs on every label, so text can never grow a button past its slot.
--   * the middle of the screen stays clear: no banner, no pill, no tag in the centre.
--   * cards keep a margin from the screen edge and a gap between themselves, so two never touch or clip.
--
-- No Roblox API is used, so `scripts/measure_hud.luau` can run this exact file headless and print the
-- real numbers at three screen sizes. A rectangle is `{ x, y, w, h }` in pixels, top-left origin.

local HudLayout = {}

HudLayout.MIN_TOUCH = 44 -- px, the short side of any touch target
HudLayout.MAX_BUTTON = 92 -- px, so a tablet button does not become a slab
HudLayout.MARGIN = 12 -- px from any screen edge
HudLayout.GAP_MIN = 6
HudLayout.GAP_MAX = 12
HudLayout.BAR_SHARE = 0.96 -- the row uses the width up to this share, margins first
HudLayout.TOP_HEIGHT = 52
HudLayout.BANNER_HEIGHT = 34
-- The card is 72 x 130 px at 320 px wide, with 6 px of inner padding and 6 px between cards
-- (docs/CARD-UI-SPEC.md). The top 60 x 56 is her art and the footer under it is three rows: her name (two
-- lines, 16 px BuilderSansBold down to 13 so it is never cut), the rarity word at 12 px, the level at 12 px.
HudLayout.CARD_W = 72
HudLayout.CARD_H = 130
HudLayout.CARD_PAD = 6
HudLayout.CARD_GAP = 6
HudLayout.CARD_RADIUS = 8
HudLayout.CARD_NAME = 16
HudLayout.CARD_LINE = 12

-- The bag fits the screen (owner's word, 13 Dec 2026): 340 px is the ceiling and 12 px is kept on each
-- side, so a 320 px screen gets 296 px. Both close buttons are 100 x 26 and need room: 112 px is the floor.
HudLayout.BAG_MAX = 340
HudLayout.BAG_MARGIN = 12
HudLayout.BAG_CLOSE_W = 100
HudLayout.BAG_CLOSE_H = 26
HudLayout.BAG_MIN = HudLayout.BAG_CLOSE_W + 2 * 6

function HudLayout.bagWidth(screenWidth: number): number
	return math.max(HudLayout.BAG_MIN, math.min(HudLayout.BAG_MAX, screenWidth - HudLayout.BAG_MARGIN * 2))
end

-- 3 columns at 320 px wide, 4 at 360, 5 at 480: a row of n cards is n * 72 + (n - 1) * 6 px.
-- A card never draws under its design size, so a panel too narrow for 3 columns gets 2, not smaller cards
-- (owner's word, 13 Dec 2026: the card must not look smaller than it is).
function HudLayout.cardColumns(width: number): number
	if width >= 480 then
		return 5
	elseif width >= 360 then
		return 4
	elseif width >= HudLayout.CARD_W * 3 + HudLayout.CARD_GAP * 2 then
		return 3
	end
	return 2
end

-- the six bottom buttons, in the order Pyro agreed
HudLayout.BUTTONS = { "BAG", "GEMS", "PARTY", "MAP", "SHOP", "SET" }

type Rect = { x: number, y: number, w: number, h: number }

local function rect(x: number, y: number, w: number, h: number): Rect
	return { x = x, y = y, w = w, h = h }
end

HudLayout.rect = rect

-- Pass 146: the NPC talk box. ONE box, one short line, and it sits in its own band: centred, clear above
-- the bottom bar, and far enough from the middle that the bag panel (340 x 260, centred) never touches it.
-- Pass 147: the talk box follows the bag's width rule - `min(340, screen - 24)` - and holds the shared
-- 100 x 26 close button, one name line and three short lines. At 320 px wide it is 296 px, like the bag.
HudLayout.TALK_H = 110
HudLayout.TALK_GAP = 8
HudLayout.TALK_MARGIN = 12
HudLayout.BAG_PANEL_H = 260 -- BagClient's PANEL_H

-- The guide card: the quest panel GuidanceHud draws at the left, 566 x 96 at (12, 214).
function HudLayout.guideRect()
	return rect(12, 214, 566, 96)
end

-- The bag panel's rectangle, from the same numbers BagClient uses: the width fits the screen and the panel
-- stands in the middle of it.
function HudLayout.bagRect(vp, panelHeight: number)
	local w = HudLayout.bagWidth(vp.w)
	local h = math.max(1, panelHeight)
	return rect((vp.w - w) / 2, (vp.h - h) / 2, w, h)
end

-- The talk band: centred on the screen, its top edge 8 px above the bottom bar's top edge. If that band
-- would sit on the bag panel or the guide card, the box moves up above the guide card instead. If neither
-- band is clear (a 360 px tall screen is that tight), the first band is kept and the box hides while a
-- panel is open, which `TalkBox` does.
function HudLayout.talkBox(vp)
	local bar = HudLayout.bottomBar(vp)
	local margin = math.max(HudLayout.TALK_MARGIN, vp.short * 0.02)
	local w = math.min(HudLayout.BAG_MAX, vp.w - HudLayout.TALK_MARGIN * 2)
	local h = HudLayout.TALK_H
	local x = (vp.w - w) / 2
	local guide = HudLayout.guideRect()
	local bag = HudLayout.bagRect(vp, HudLayout.BAG_PANEL_H)
	local top = HudLayout.topBar(vp)
	local banner = HudLayout.banner(vp)
	local first = rect(x, bar.row.y - HudLayout.TALK_GAP - h, w, h)
	-- the bars and the guide card are always on screen when they show, so they are the hard rule; the bag is
	-- a panel that opens and closes, so the box gives way to it instead of moving for it
	local hard = function(r)
		return HudLayout.crosses(r, guide) or HudLayout.crosses(r, top) or HudLayout.crosses(r, banner)
			or HudLayout.crosses(r, bar.row)
	end
	if not hard(first) and not HudLayout.crosses(first, bag) then
		return first
	end
	local second = rect(x, guide.y - HudLayout.TALK_GAP - h, w, h)
	if not hard(second) then
		return second
	end
	return first
end

-- Two rectangles touch or cross. A gap of exactly one pixel is clear. (`HudLayout.overlaps` is the older
-- list version further down, so this one is named for the pair it takes.)
function HudLayout.crosses(a, b): boolean
	return a.x < b.x + b.w and b.x < a.x + a.w and a.y < b.y + b.h and b.y < a.y + a.h
end

function HudLayout.viewport(width: number, height: number)
	local w = math.max(1, width)
	local h = math.max(1, height)
	return { w = w, h = h, short = math.min(w, h), long = math.max(w, h) }
end

-- A display name for anything the HUD prints. No raw instance name ever reaches the screen:
-- `HG_Pickaxe` -> `Pickaxe`, `Starter_pick` -> `Starter pick`, `Party [Q]` -> `Party`.
function HudLayout.displayName(instanceName: string?): string
	local text = tostring(instanceName or "")
	-- drop a trailing key hint like " [Q]" before anything else, so it never survives the strip
	text = string.gsub(text, "%s*%[[^%]]*%]%s*$", "")
	text = string.gsub(text, "^HG_", "")
	text = string.gsub(text, "_", " ")
	text = string.gsub(text, "%s+", " ")
	text = string.gsub(text, "^%s+", "")
	text = string.gsub(text, "%s+$", "")
	if text == "" then
		return "Item"
	end
	return string.upper(string.sub(text, 1, 1)) .. string.sub(text, 2)
end

-- One row, centred, sized by shares of the short edge. Returns the button side, the gap, the row rect
-- and one rect per button. At 320 px wide the side lands on 44 px and the row still fits; the gap gives
-- way before the button does.
function HudLayout.bottomBar(vp, count: number?)
	local n = math.max(1, count or #HudLayout.BUTTONS)
	local short = vp.short
	local gap = math.clamp(short * 0.02, HudLayout.GAP_MIN, HudLayout.GAP_MAX)
	local margin = math.max(HudLayout.MARGIN, short * 0.02)
	local available = math.min(vp.w * HudLayout.BAR_SHARE, vp.w - margin * 2)
	local side = (available - gap * (n - 1)) / n
	side = math.min(side, HudLayout.MAX_BUTTON, short * 0.26)
	if side < HudLayout.MIN_TOUCH then
		-- give the gap back first: one row beats a 44 px floor broken silently
		gap = HudLayout.GAP_MIN
		side = (available - gap * (n - 1)) / n
	end
	local rowW = side * n + gap * (n - 1)
	local rowX = (vp.w - rowW) / 2
	local rowY = vp.h - margin - side
	local rects: { Rect } = {}
	for i = 1, n do
		rects[i] = rect(rowX + (i - 1) * (side + gap), rowY, side, side)
	end
	return {
		side = side,
		gap = gap,
		row = rect(rowX, rowY, rowW, side),
		buttons = rects,
		shortSide = side, -- the short side of a square button
	}
end

-- The top strip: NEXT, the pick chip. Pyro: this one is fine, so nothing moves it but the safe margin.
function HudLayout.topBar(vp)
	local margin = HudLayout.MARGIN
	local height = if vp.short < 420 then 44 else HudLayout.TOP_HEIGHT
	return rect(margin, margin, vp.w - margin * 2, height)
end

-- The red banner used to float mid-screen. It now hangs off the bottom edge of the top bar, never wider
-- than the bar, so it reads as part of the top strip.
function HudLayout.banner(vp)
	local top = HudLayout.topBar(vp)
	local height = if vp.short < 420 then 28 else HudLayout.BANNER_HEIGHT
	-- the strip keeps its left end for the inline hint, so the two never sit on each other
	local inset = math.min(86, top.w * 0.22) + 8
	return rect(top.x + inset, top.y + top.h + 6, top.w - inset, height)
end

-- TOO FAR is a small inline hint. It shares the banner strip, on the left, so neither one sits in the
-- middle of the screen and the view stays clear.
function HudLayout.hint(vp)
	local top = HudLayout.topBar(vp)
	local banner = HudLayout.banner(vp)
	return rect(top.x, banner.y + 4, math.min(86, top.w * 0.22), banner.h - 8)
end

-- Cards at the right edge: a margin from the edge, a gap between cards, and only as many as fit above
-- the bottom bar. The list never clips off the screen.
function HudLayout.edgeCards(vp, count: number)
	local margin = HudLayout.MARGIN
	local gap = 10
	local bottom = HudLayout.bottomBar(vp).row.y - gap
	local banner = HudLayout.banner(vp)
	local top = banner.y + banner.h + gap
	local room = math.max(0, bottom - top)
	local fit = math.max(0, math.floor((room + gap) / (HudLayout.CARD_H + gap)))
	local n = math.min(count, fit)
	local rects: { Rect } = {}
	for i = 1, n do
		rects[i] = rect(vp.w - margin - HudLayout.CARD_W, top + (i - 1) * (HudLayout.CARD_H + gap),
			HudLayout.CARD_W, HudLayout.CARD_H)
	end
	return rects
end

function HudLayout.intersects(a: Rect, b: Rect): boolean
	return a.x < b.x + b.w and b.x < a.x + a.w and a.y < b.y + b.h and b.y < a.y + a.h
end

-- Every pair of visible rectangles that overlap. The HUD gate calls this over every element it drew.
function HudLayout.overlaps(rects: { Rect })
	local found = {}
	for i = 1, #rects do
		for j = i + 1, #rects do
			if HudLayout.intersects(rects[i], rects[j]) then
				table.insert(found, { i, j })
			end
		end
	end
	return found
end

-- The middle band is the space between the top strip and the bottom row. It must be empty: nothing may
-- be drawn there, and this returns the share of the screen width that is clear across the band.
function HudLayout.middleBand(vp, elements: { Rect }?)
	local strip = HudLayout.banner(vp)
	local row = HudLayout.bottomBar(vp).row
	-- the band starts under the banner strip: the top bar and the banner are chrome, not the view
	local bandTop = strip.y + strip.h
	local band = rect(0, bandTop, vp.w, math.max(0, row.y - bandTop))
	local covered = {}
	for _, r in ipairs(elements or {}) do
		if HudLayout.intersects(r, band) then
			local lo = math.max(r.x, band.x)
			local hi = math.min(r.x + r.w, band.x + band.w)
			if hi > lo then
				table.insert(covered, { lo = lo, hi = hi })
			end
		end
	end
	table.sort(covered, function(a, b) return a.lo < b.lo end)
	local empty = 0
	local cursor = band.x
	for _, span in ipairs(covered) do
		if span.lo > cursor then
			empty += span.lo - cursor
		end
		cursor = math.max(cursor, span.hi)
	end
	if band.x + band.w > cursor then
		empty += band.x + band.w - cursor
	end
	-- the widest clear run in the band, and the clear share of the central half of the screen
	local widest = 0
	local runStart = band.x
	for _, span in ipairs(covered) do
		widest = math.max(widest, span.lo - runStart)
		runStart = math.max(runStart, span.hi)
	end
	widest = math.max(widest, band.x + band.w - runStart)

	local centreLo = band.x + band.w * 0.25
	local centreHi = band.x + band.w * 0.75
	local blocked = 0
	for _, span in ipairs(covered) do
		local lo = math.max(span.lo, centreLo)
		local hi = math.min(span.hi, centreHi)
		if hi > lo then
			blocked += hi - lo
		end
	end
	return {
		rect = band,
		emptyShare = if vp.w > 0 then widest / vp.w else 1,
		centreClear = if (centreHi - centreLo) > 0 then 1 - blocked / (centreHi - centreLo) else 1,
		intruders = #covered,
	}
end

-- The share of the central half of the screen that no element covers. It must be 1: nothing in the
-- middle, whether it is chrome or a world tag.
function HudLayout.centreClear(vp, elements: { Rect }?)
	local band = HudLayout.middleBand(vp)
	local seen = {}
	for _, r in ipairs(elements or {}) do
		local lo = math.max(r.x, vp.w * 0.375)
		local hi = math.min(r.x + r.w, vp.w * 0.625)
		if hi > lo and r.y < band.rect.y + band.rect.h and r.y + r.h > band.rect.y then
			table.insert(seen, { lo = lo, hi = hi })
		end
	end
	table.sort(seen, function(a, b) return a.lo < b.lo end)
	local blocked = 0
	local cursor = vp.w * 0.375
	for _, span in ipairs(seen) do
		local lo = math.max(span.lo, cursor)
		if span.hi > lo then
			blocked += span.hi - lo
			cursor = math.max(cursor, span.hi)
		end
	end
	local span = vp.w * 0.25
	return if span > 0 then math.max(0, 1 - blocked / span) else 1
end

-- A world tag (the rarity pill) is clamped into the play area and hidden when it would land on a
-- reserved panel. That is how COMMON stops covering a tooltip: the tag stays on its own seam.
function HudLayout.clampTag(vp, x: number, y: number, tagW: number, tagH: number, reserved: { Rect }?): Rect?
	local top = HudLayout.topBar(vp)
	local row = HudLayout.bottomBar(vp).row
	local lo = math.max(HudLayout.MARGIN, top.y + top.h + 4)
	local hi = math.min(vp.h - HudLayout.MARGIN - tagH, row.y - tagH - 4)
	local r = rect(
		math.clamp(x - tagW / 2, HudLayout.MARGIN, vp.w - HudLayout.MARGIN - tagW),
		math.clamp(y - tagH, lo, math.max(lo, hi)),
		tagW,
		tagH)
	for _, panel in ipairs(reserved or {}) do
		if HudLayout.intersects(r, panel) then
			return nil
		end
	end
	-- a tag in the clear middle is refused: the central quarter of the band is the player's view
	local band = HudLayout.middleBand(vp)
	local centre = rect(band.rect.x + band.rect.w * 0.375, band.rect.y, band.rect.w * 0.25, band.rect.h)
	if band.rect.h > 0 and HudLayout.intersects(r, centre) then
		return nil
	end
	return r
end

return HudLayout
