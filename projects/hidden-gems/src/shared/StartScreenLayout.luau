--!strict
-- Pure geometry for the start screen. No Roblox globals: the client passes the viewport
-- size and the headless gate can prove every supported layout has no overlapping bands.
--
-- The title is the only element that scales with the viewport. Type stays at fixed readable
-- sizes; the card and button are clamped to a minimum touch size. Compact applies to short
-- viewports (phone landscape and small tablets), not just narrow ones.

export type Viewport = {
	x: number,
	y: number,
}

export type Box = {
	top: number,
	bottom: number,
}

export type Layout = {
	compact: boolean,
	title_scale: number,
	title_y: number,
	title_h: number,
	kicker_y: number,
	kicker_h: number,
	subtitle_y: number,
	subtitle_h: number,
	subtitle_text: number,
	card_y: number,
	card_h: number,
	card_w: number,
	button_y: number,
	button_h: number,
	button_w: number,
	hint_y: number,
	hint_h: number,
	footer_y: number,
	footer_h: number,
}

local TITLE_H = 190
local KICKER_H = 18
local SUBTITLE_H = 24
local CARD_H = 150
local HINT_H = 18
local FOOTER_H = 14

local function clamp(value: number, low: number, high: number): number
	return math.max(low, math.min(high, value))
end

local StartScreenLayout = {}

function StartScreenLayout.compute(viewport: Viewport): Layout
	local compact = viewport.y < 700
	-- In a short landscape frame the height, not the width, decides whether the title fits.
	-- A tall desktop frame can carry a bigger masthead; the bands below still cascade so no
	-- viewport can put two bands on top of each other.
	local scale = if compact
		then clamp(viewport.y / 1000, 0.38, 0.62)
		else clamp(viewport.x / 1200, 0.52, if viewport.y >= 900 then 1.15 else 1)
	local button_h = if compact then 56 else 72
	local subtitle_text = if viewport.x < 600 then 16 elseif compact then 16 else 22
	local card_max = if compact then 620 elseif viewport.x >= 1800 then 900 else 760
	local button_max = if compact then 360 elseif viewport.x >= 1800 then 540 else 440
	local kicker_y = viewport.y * (if compact then 0.055 else 0.1)
	local title_h = TITLE_H * scale
	local title_y = if compact
		then viewport.y * 0.18
		else math.max(viewport.y * 0.25, kicker_y + KICKER_H / 2 + title_h / 2 + 8)
	local subtitle_y = if compact
		then viewport.y * 0.315
		else math.max(viewport.y * 0.4, title_y + title_h / 2 + SUBTITLE_H / 2 + 12)
	local card_y = if compact
		then viewport.y * 0.55
		else math.max(viewport.y * 0.56, subtitle_y + SUBTITLE_H / 2 + CARD_H / 2 + 10)
	local button_y = if compact
		then viewport.y * 0.82
		else math.max(viewport.y * 0.74, card_y + CARD_H / 2 + button_h / 2 + 16)
	local hint_y = if compact
		then viewport.y * 0.93
		else math.max(viewport.y * 0.86, button_y + button_h / 2 + HINT_H / 2 + 8)
	local footer_y = if compact
		then viewport.y * 0.98
		else math.max(viewport.y * 0.95, hint_y + HINT_H / 2 + FOOTER_H / 2 + 6)
	return {
		compact = compact,
		title_scale = scale,
		title_y = title_y,
		title_h = title_h,
		kicker_y = kicker_y,
		kicker_h = KICKER_H,
		subtitle_y = subtitle_y,
		subtitle_h = SUBTITLE_H,
		subtitle_text = subtitle_text,
		card_y = card_y,
		card_h = CARD_H,
		card_w = clamp(viewport.x * 0.86, 280, card_max),
		button_y = button_y,
		button_h = button_h,
		button_w = clamp(viewport.x * 0.72, 238, button_max),
		hint_y = hint_y,
		hint_h = HINT_H,
		footer_y = footer_y,
		footer_h = FOOTER_H,
	}
end

local function box(center: number, height: number): Box
	return {
		top = center - height / 2,
		bottom = center + height / 2,
	}
end

local function ordered(upper: Box, lower: Box): boolean
	return upper.top >= 0 and upper.bottom <= lower.top and lower.bottom <= 1e9
end

function StartScreenLayout.problems(layout: Layout, viewport: Viewport): { string }
	local problems: { string } = {}
	local kicker = box(layout.kicker_y, layout.kicker_h)
	local title = box(layout.title_y, layout.title_h)
	local subtitle = box(layout.subtitle_y, layout.subtitle_h)
	local card = box(layout.card_y, layout.card_h)
	local button = box(layout.button_y, layout.button_h)
	local hint = box(layout.hint_y, layout.hint_h)
	local footer = box(layout.footer_y, layout.footer_h)

	if not ordered(kicker, title) then
		table.insert(problems, "kicker overlaps the title")
	end
	if not ordered(title, subtitle) then
		table.insert(problems, "title overlaps the subtitle")
	end
	if not ordered(subtitle, card) then
		table.insert(problems, "subtitle overlaps the research card")
	end
	if not ordered(card, button) then
		table.insert(problems, "research card overlaps PLAY")
	end
	if not ordered(button, hint) then
		table.insert(problems, "PLAY overlaps the hint")
	end
	if not ordered(hint, footer) then
		table.insert(problems, "hint overlaps the footer")
	end
	if footer.bottom > viewport.y then
		table.insert(problems, "footer falls below the viewport")
	end
	if layout.card_w > viewport.x - 16 then
		table.insert(problems, "research card is wider than the safe frame")
	end
	if layout.button_w > viewport.x - 16 then
		table.insert(problems, "PLAY is wider than the safe frame")
	end
	if layout.button_h < 44 then
		table.insert(problems, "PLAY hit box is under 44 pixels")
	end
	if layout.card_h < 140 then
		table.insert(problems, "research card is too short for its copy")
	end
	if layout.title_scale <= 0 then
		table.insert(problems, "title scale is not positive")
	end
	return problems
end

return StartScreenLayout
