--!strict
-- Pure geometry for the Muse gallery. Keeping this out of Main.client means the phone
-- layouts can be tested without Roblox and the short-landscape clamp cannot regress.
--
-- Wide (760 px and up): a 940 x 590 modal scaled down to fit, 4 x 3 cells.
-- Compact (below 760 px): a 320-420 px modal at 1:1, 2 columns in a vertical scroller.

local MuseLayout = {}

export type Layout = {
	compact: boolean,
	modalWidth: number,
	modalHeight: number,
	scale: number,
	headerWidth: number,
	subtitleWidth: number,
	closeSize: number,
	closeTextSize: number,
	gridX: number,
	gridY: number,
	gridWidth: number,
	gridHeight: number,
	cellWidth: number,
	cellHeight: number,
	columns: number,
	rows: number,
	canvasHeight: number,
	footX: number,
	footY: number,
	footWidth: number,
	footHeight: number,
}

local CARD_COUNT = 12
local CARD_HEIGHT = 148
local GAP = 8
local ROW_GAP = 6

local function clamp(value: number, minimum: number, maximum: number): number
	return math.min(maximum, math.max(minimum, value))
end

function MuseLayout.for_viewport(viewportX: number, viewportY: number): Layout
	local vx = math.max(1, viewportX)
	local vy = math.max(1, viewportY)
	-- Short landscape phones are compact even when they are wide enough for four columns;
	-- a 760 x 240 viewport cannot fit the 590 px modal's 0.45 scale floor.
	local compact = vx < 760 or vy < 420

	if compact then
		-- Never clamp the modal wider than the actual viewport. At 240 px wide the cells
		-- get small, but the album is still reachable and scrolls instead of clipping.
		local width = math.min(420, math.max(math.min(320, vx), vx - 16))
		-- Never force a 460 px modal onto a 360 px landscape phone. The 120 px floor
		-- leaves a measurable header/footer while the grid itself scrolls.
		local height = math.min(620, math.max(120, vy - 16))
		local gridWidth = width - 24
		local gridHeight = math.max(0, height - 120)
		local columns = 2
		local rows = math.ceil(CARD_COUNT / columns)
		return {
			compact = true,
			modalWidth = width,
			modalHeight = height,
			scale = 1,
			headerWidth = width - 76,
			subtitleWidth = width - 76,
			closeSize = 44,
			closeTextSize = 18,
			gridX = 12,
			gridY = 78,
			gridWidth = gridWidth,
			gridHeight = gridHeight,
			cellWidth = (gridWidth - GAP) / columns,
			cellHeight = CARD_HEIGHT,
			columns = columns,
			rows = rows,
			canvasHeight = rows * CARD_HEIGHT + (rows - 1) * ROW_GAP,
			footX = 12,
			footY = 32,
			footWidth = width - 24,
			footHeight = 28,
		}
	end

	local scale = clamp(math.min(1, (vx - 32) / 940, (vy - 32) / 590), 0.45, 1)
	return {
		compact = false,
		modalWidth = 940,
		modalHeight = 590,
		scale = scale,
		headerWidth = 460,
		subtitleWidth = 700,
		closeSize = 44 / scale,
		closeTextSize = clamp(18 / scale, 18, 40),
		gridX = 30,
		gridY = 78,
		gridWidth = 880,
		gridHeight = 456,
		cellWidth = 208,
		cellHeight = CARD_HEIGHT,
		columns = 4,
		rows = 3,
		canvasHeight = 3 * CARD_HEIGHT + 2 * ROW_GAP,
		footX = 30,
		footY = 550,
		footWidth = 880,
		footHeight = 18,
	}
end

return MuseLayout
