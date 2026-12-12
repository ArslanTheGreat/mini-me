--!strict
-- ReplicatedStorage/Shared/GradeLabel
-- The one place that turns a saved core into a grade name. A core carries BOTH `gradeName` (a string,
-- 'I' to 'V') and `grade` (a number, 1 to 5). Claim and Shop compared the number against names and
-- never matched, so this rule lives here, once, and both of them call it.
--
-- No Roblox API is used, so `tests/grade.spec.luau` can run this exact file headless.

local GradeLabel = {}

-- gradeName if the core has one, else the number as a string, else "I". Never errors on a bare table.
function GradeLabel.of(core: any): string
	if type(core) ~= "table" then
		return "I"
	end
	local name = core.gradeName
	if type(name) == "string" and name ~= "" then
		return name
	end
	local number = core.grade
	if type(number) == "number" then
		return tostring(math.floor(number))
	end
	if type(number) == "string" and number ~= "" then
		return number
	end
	return "I"
end

return GradeLabel
