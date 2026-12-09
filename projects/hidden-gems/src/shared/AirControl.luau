--!strict
-- One contract for the Sky Manta's high lane and boarding reach. VehicleBay reads
-- every value here, and the headless spec exercises the pure altitude function.

export type AirControl = {
	cruiseOffset: number,
	climbStuds: number,
	minOffset: number,
	boardRange: number,
	groundBoardRange: number,
	clamp_climb: (number?) -> number,
	target_y: (number, number, number?) -> number,
	board_range: (string) -> number,
}

local Air = {} :: AirControl
Air.cruiseOffset = 72
Air.climbStuds = 200
Air.minOffset = 4
Air.boardRange = 82
Air.groundBoardRange = 24

function Air.clamp_climb(value: number?): number
	if value == nil or value ~= value or value == math.huge or value == -math.huge then
		return 0
	end
	return math.clamp(value, -1, 1)
end

function Air.target_y(cruise: number, skyTop: number, climb: number?): number
	return math.max(skyTop + Air.minOffset, cruise + Air.clamp_climb(climb) * Air.climbStuds)
end

function Air.board_range(mode: string): number
	return if mode == "air" then Air.boardRange else Air.groundBoardRange
end

return Air
