--!strict
-- The Manta climb must be a pure, finite contract before VehicleBay touches a
-- chassis. This catches NaN requests and prompt/boarding range drift headlessly.

local Air = require("../src/shared/AirControl")
local WorldPlan = require("../src/shared/WorldPlan")

local failures = 0
local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

check("cruise stays above Skyreach", Air.cruiseOffset > Air.minOffset)
check("Space reaches a higher lane", Air.target_y(402, 330, 1) == 602, tostring(Air.target_y(402, 330, 0)))
local skyMax: number = 0
for _, layer in WorldPlan.layers() do
	if layer.id == "sky" then
		skyMax = layer.maxY
	end
end
check("the top lane stays inside the sky volume", skyMax > 0 and Air.target_y(402, 330, 1) <= skyMax, tostring(skyMax))
check("Shift settles just above the sky pad", Air.target_y(402, 330, -1) == 334, tostring(Air.target_y(402, 330, 0)))
check("neutral climb holds cruise", Air.target_y(402, 330, 0) == 402)
check("NaN is rejected", Air.clamp_climb(0 / 0) == 0)
check("positive infinity is rejected", Air.clamp_climb(math.huge) == 0)
check("negative infinity is rejected", Air.clamp_climb(-math.huge) == 0)
check("climb is clamped", Air.clamp_climb(8) == 1 and Air.clamp_climb(-8) == -1)
check("air prompt reaches the high lane", Air.board_range("air") == 82)
check("ground prompt keeps its tight reach", Air.board_range("water") == 24)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("air control spec: %d failed", failures))
end
