--!strict
-- Headless spec for the pure Muse gallery geometry. This is where short-landscape
-- overflow and close/subtitle overlap get caught without a Roblox viewport.

local MuseLayout = require("../src/shared/MuseLayout")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local viewports: { { vx: number, vy: number, label: string } } = {
	{ vx = 240, vy = 320, label = "tiny portrait" },
	{ vx = 320, vy = 240, label = "tiny landscape" },
	{ vx = 390, vy = 844, label = "phone portrait" },
	{ vx = 700, vy = 360, label = "short landscape" },
	{ vx = 760, vy = 240, label = "very short landscape" },
	{ vx = 760, vy = 360, label = "wide short" },
	{ vx = 900, vy = 360, label = "wide short phone" },
	{ vx = 800, vy = 600, label = "small desktop" },
	{ vx = 1280, vy = 720, label = "desktop" },
}

for _, row in viewports do
	local vx, vy, label = row.vx, row.vy, row.label
	local layout = MuseLayout.for_viewport(vx, vy)
	check(
		label .. " modal width fits",
		layout.modalWidth * layout.scale <= vx + 0.01,
		tostring(layout.modalWidth * layout.scale) .. " > " .. tostring(vx)
	)
	check(
		label .. " modal height fits",
		layout.modalHeight * layout.scale <= vy + 0.01,
		tostring(layout.modalHeight * layout.scale) .. " > " .. tostring(vy)
	)
	check(label .. " close is at least 44 actual px", layout.closeSize * layout.scale >= 43.9, tostring(layout.closeSize * layout.scale))
	check(
		label .. " close cannot cover the subtitle",
		16 + layout.subtitleWidth <= layout.modalWidth - 10,
		tostring(16 + layout.subtitleWidth) .. " > " .. tostring(layout.modalWidth - 10)
	)
	check(
		label .. " columns fit the grid",
		layout.columns * layout.cellWidth + (layout.columns - 1) * 8 <= layout.gridWidth + 0.01,
		tostring(layout.columns * layout.cellWidth + (layout.columns - 1) * 8) .. " > " .. tostring(layout.gridWidth)
	)
	check(label .. " grid starts below the header", layout.gridY >= 60, tostring(layout.gridY))
	check(
		label .. " grid ends above the footer",
		layout.gridY + layout.gridHeight <= layout.modalHeight,
		tostring(layout.gridY + layout.gridHeight) .. " > " .. tostring(layout.modalHeight)
	)
	check(label .. " all twelve cards have a row", layout.rows * layout.columns >= 12, tostring(layout.rows * layout.columns))
	check(
		label .. " canvas covers every row",
		layout.canvasHeight >= layout.rows * layout.cellHeight + (layout.rows - 1) * 6,
		tostring(layout.canvasHeight)
	)
end

local short = MuseLayout.for_viewport(700, 360)
check("short landscape uses the compact layout", short.compact)
local veryShort = MuseLayout.for_viewport(760, 240)
check("760 x 240 also uses the compact layout", veryShort.compact)
check("760 x 240 modal fits", veryShort.modalHeight <= 240 - 8, tostring(veryShort.modalHeight))
check("short landscape is not forced to 460 px", short.modalHeight <= 360 - 8, tostring(short.modalHeight))

local desktop = MuseLayout.for_viewport(1280, 720)
check("desktop uses the wide layout", not desktop.compact)
check("desktop modal is 940 x 590", desktop.modalWidth == 940 and desktop.modalHeight == 590)
check("desktop scale is one", desktop.scale == 1)
check("desktop close is 44", desktop.closeSize == 44)

local phone = MuseLayout.for_viewport(390, 844)
check("phone uses two columns", phone.compact and phone.columns == 2, tostring(phone.columns))
check("phone modal keeps type at 1:1", phone.scale == 1)
check("phone scrolls six rows", phone.rows == 6 and phone.canvasHeight >= 888, tostring(phone.canvasHeight))

if failures > 0 then
	error(string.format("%d MuseLayout checks failed", failures))
end
print("MuseLayout spec passed")
