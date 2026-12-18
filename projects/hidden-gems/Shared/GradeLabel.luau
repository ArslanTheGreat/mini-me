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
	if type(number) == "number" and (number ~= number or number == math.huge or number == -math.huge) then
		return "I"
	end
	if type(number) == "number" then
		return tostring(math.floor(number))
	end
	if type(number) == "string" and number ~= "" then
		return number
	end
	return "I"
end

-- Pass 146: the other direction. A map ore node wears ONE roman letter ('I' to 'V') and the core table
-- counts in numbers, so this is the one place the letter is turned back into a number. 'III' -> 3, 3 -> 3,
-- and anything else -> 1, never an error.
local LETTERS = { "I", "II", "III", "IV", "V" }

function GradeLabel.number(shown: any): number
	if type(shown) == "number" and (shown ~= shown or shown == math.huge or shown == -math.huge) then
		return 1
	end
	if type(shown) == "number" then
		return math.clamp(math.floor(shown), 1, #LETTERS)
	end
	local text = string.upper(tostring(shown or ""))
	for index, letter in ipairs(LETTERS) do
		if text == letter then
			return index
		end
	end
	return 1
end

-- The letter for a number, 1 -> 'I'. A node's grade is written with this, never with a bare digit.
function GradeLabel.letter(number: number): string
	if type(number) ~= "number" or number ~= number or number == math.huge or number == -math.huge then
		return "I"
	end
	return LETTERS[math.clamp(math.floor(number), 1, #LETTERS)]
end

return GradeLabel
