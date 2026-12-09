--!strict
-- Headless geometry contract for the start screen. These are the exact sizes a client
-- reports, not guesses: a layout that overlaps on phone landscape fails here before it
-- can ship.

local Layout = require("../src/shared/StartScreenLayout")

local failures = 0
local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local viewports = {
	{ name = "phone portrait 390x844", x = 390, y = 844 },
	{ name = "phone portrait 320x568", x = 320, y = 568 },
	{ name = "phone landscape 844x390", x = 844, y = 390 },
	{ name = "square tablet 600x600", x = 600, y = 600 },
	{ name = "desktop 1920x1080", x = 1920, y = 1080 },
	{ name = "desktop 1280x720", x = 1280, y = 720 },
}

for _, viewport in viewports do
	local layout = Layout.compute(viewport)
	local problems = Layout.problems(layout, viewport)
	check(viewport.name .. " has no overlapping bands", #problems == 0, table.concat(problems, "; "))
	check(viewport.name .. " keeps PLAY at 44 px or more", layout.button_h >= 44, tostring(layout.button_h))
	check(viewport.name .. " keeps the card readable", layout.card_w >= 280 and layout.card_h >= 140, string.format("%.0fx%.0f", layout.card_w, layout.card_h))
	check(viewport.name .. " keeps the card inside the frame", layout.card_w <= viewport.x - 16, tostring(layout.card_w))
	check(viewport.name .. " keeps PLAY inside the frame", layout.button_w <= viewport.x - 16, tostring(layout.button_w))
end

local landscape = Layout.compute({ x = 844, y = 390 })
check("phone landscape selects the compact mode", landscape.compact)
check("phone landscape title does not collide with its kicker", landscape.title_y - landscape.title_h / 2 >= landscape.kicker_y + landscape.kicker_h / 2)
check("phone landscape card clears the subtitle", landscape.card_y - landscape.card_h / 2 >= landscape.subtitle_y + landscape.subtitle_h / 2)
check("phone landscape PLAY clears the card", landscape.button_y - landscape.button_h / 2 >= landscape.card_y + landscape.card_h / 2)
check("phone landscape PLAY clears the hint", landscape.hint_y - landscape.hint_h / 2 >= landscape.button_y + landscape.button_h / 2)
check("phone landscape footer stays on screen", landscape.footer_y + landscape.footer_h / 2 <= 390)

local portrait = Layout.compute({ x = 390, y = 844 })
check("portrait stays in the normal mode", not portrait.compact)
check("portrait title is capped", portrait.title_scale <= 0.95, tostring(portrait.title_scale))
check("portrait PLAY is 72 px", portrait.button_h == 72, tostring(portrait.button_h))

local tablet = Layout.compute({ x = 600, y = 600 })
check("square tablet uses compact geometry", tablet.compact)
check("square tablet card clears PLAY", tablet.button_y - tablet.button_h / 2 >= tablet.card_y + tablet.card_h / 2)

print(string.format("%d checks failed across %d viewports", failures, #viewports))
if failures > 0 then
	error(string.format("start screen layout spec: %d failed", failures))
end
